#!/usr/bin/env python3
"""
GAIL Empires — AI Exam Auditor, Updater & Incremental Voice Diff Pipeline (Bloco B)
===================================================================================

Subcommands:
  validate    Validate schema, IDs, Boss/Audio links, and section coverage of content/gail-pack.json
  audit       Audit all questions + Mestre Orion briefings against 2026 GAIL Exam Guide using Gemini,
              plus propose new questions for syllabus gaps. Writes staging files ONLY (human-in-the-loop):
                - content/proposed_updates.json
                - content/exam_audit_report.md
  apply       Validate and apply approved items ("approved": true, or --all) from proposed_updates.json
              into content/gail-pack.json, bumping examVersion & recalculating briefing scriptHash.
  diff-voice  Compare briefing scriptHash in content/gail-pack.json vs content/voice_manifest.json
              and report (or regenerate with --regen via ElevenLabs) ONLY changed MP3 files.

Zero external Python dependencies required (standard library only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
PACK_PATH = CONTENT_DIR / "gail-pack.json"
MANIFEST_PATH = CONTENT_DIR / "voice_manifest.json"
REF_PATH = CONTENT_DIR / "exam_reference_2026.md"
PROPOSED_PATH = CONTENT_DIR / "proposed_updates.json"
REPORT_PATH = CONTENT_DIR / "exam_audit_report.md"

GEMINI_OPENAI_URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
DEFAULT_MODEL = "gemini-3.5-flash"
FALLBACK_MODELS = [
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3-flash-preview",
    "gemini-flash-latest",
]

# Deterministic legacy / rebranded terms to pre-flag across questions & briefings
LEGACY_PATTERNS: list[tuple[str, str, re.Pattern[str]]] = [
    ("Vertex AI", "Gemini Enterprise Agent Platform (Agent Platform)", re.compile(r"\bVertex\s+AI\b", re.I)),
    ("Vertex AI Studio", "Agent Studio", re.compile(r"\bVertex\s+AI\s+Studio\b", re.I)),
    ("Vertex AI Search", "Agent Search", re.compile(r"\bVertex\s+AI\s+Search\b", re.I)),
    ("Agentspace", "Gemini Enterprise", re.compile(r"\bAgentspace\b", re.I)),
    ("NotebookLM", "Gemini Notebook", re.compile(r"\bNotebookLM\b", re.I)),
    ("PaLM", "Gemini (modelo atual; PaLM legado)", re.compile(r"\bPaLM(?:\s*2)?\b", re.I)),
    ("Duet AI", "Gemini for Google Workspace / Google Cloud", re.compile(r"\bDuet\s+AI\b", re.I)),
    ("Dialogflow", "Conversational Agents (Customer Engagement Suite)", re.compile(r"\bDialogflow(?:\s+CX|\s+ES)?\b", re.I)),
    ("Bard", "Gemini app", re.compile(r"\bBard\b")),
    ("Gemini Code Assist", "Google Antigravity (Gemini Enterprise)", re.compile(r"\bGemini\s+Code\s+Assist\b", re.I)),
]

VALID_TERRITORIES = {
    "fundamentos": 1,
    "modelos": 1,
    "prompts_workspace": 3,
    "rag_embasamento": 3,
    "agentes": 2,
    "cloud_mlops": 2,
    "etica_seguranca": 4,
}


def sha12(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()[:12]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def find_legacy_terms(obj: Any) -> list[str]:
    blob = json.dumps(obj, ensure_ascii=False)
    hits: list[str] = []
    for label, _, pat in LEGACY_PATTERNS:
        if pat.search(blob):
            hits.append(label)
    return hits


def read_guide_text(guide_path: Path | None) -> str:
    target = guide_path or REF_PATH
    if not target.exists():
        raise FileNotFoundError(f"Reference guide not found: {target}")
    if target.suffix.lower() != ".pdf":
        return target.read_text(encoding="utf-8")

    # PDF extraction fallback chain: pypdf -> pdftotext
    try:
        import pypdf  # type: ignore

        reader = pypdf.PdfReader(str(target))
        return "\n\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        pass
    if shutil.which("pdftotext"):
        res = subprocess.run(["pdftotext", str(target), "-"], capture_output=True, text=True, check=True)
        return res.stdout
    raise RuntimeError(
        f"Cannot read PDF {target} without 'pypdf' or 'pdftotext'. "
        "Pass a .md/.txt guide or install pypdf (`pip install pypdf`)."
    )


_STICKY_MODEL: str | None = None


def call_gemini_json(
    system_prompt: str,
    user_prompt: str,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.15,
    max_retries: int = 2,
) -> dict[str, Any]:
    global _STICKY_MODEL
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set.")

    preferred = _STICKY_MODEL or model
    candidates: list[str] = []
    for m in [preferred, model, *FALLBACK_MODELS]:
        if m and m not in candidates:
            candidates.append(m)

    last_err: Exception | None = None
    for cand_model in candidates:
        payload = {
            "model": cand_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "response_format": {"type": "json_object"},
            "temperature": temperature,
        }
        raw_bytes = json.dumps(payload, ensure_ascii=False).encode("utf-8")

        for attempt in range(1, max_retries + 1):
            req = urllib.request.Request(
                GEMINI_OPENAI_URL,
                data=raw_bytes,
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                content = body["choices"][0]["message"]["content"]
                cleaned = content.strip()
                if cleaned.startswith("```"):
                    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
                    cleaned = re.sub(r"\s*```$", "", cleaned)
                if cand_model != preferred:
                    _STICKY_MODEL = cand_model
                    print(f"    [fallback ok] switched active model to {cand_model}", flush=True)
                return json.loads(cleaned)
            except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
                last_err = exc
                if isinstance(exc, urllib.error.HTTPError):
                    err_body = exc.read().decode("utf-8", errors="replace")[:260]
                    print(f"  [{cand_model} retry {attempt}/{max_retries}] HTTP {exc.code}: {err_body}", file=sys.stderr, flush=True)
                    if exc.code in (400, 401, 403):
                        raise RuntimeError(f"Gemini API fatal HTTP {exc.code}: {err_body}") from exc
                    if exc.code == 404:
                        break  # try next fallback model immediately
                else:
                    print(f"  [{cand_model} retry {attempt}/{max_retries}] {type(exc).__name__}: {exc}", file=sys.stderr, flush=True)
                if attempt < max_retries:
                    time.sleep(2.0 * attempt)

    raise RuntimeError(f"Gemini API call failed across {candidates}: {last_err}")


def validate_question_obj(
    q: dict[str, Any],
    valid_boss_keys: set[str],
    valid_audio_ids: set[str],
) -> list[str]:
    errs: list[str] = []
    qid = q.get("id", "<missing>")
    if not isinstance(q.get("id"), str) or not q["id"].strip():
        errs.append(f"{qid}: missing non-empty string 'id'")
    terr = q.get("terr")
    if terr not in VALID_TERRITORIES:
        errs.append(f"{qid}: invalid 'terr'={terr!r}")
    elif q.get("sectionNumber") != VALID_TERRITORIES[terr]:
        errs.append(f"{qid}: sectionNumber={q.get('sectionNumber')} mismatches terr={terr} (expected {VALID_TERRITORIES[terr]})")
    for field in ("prompt", "hint", "exp", "relic"):
        if not isinstance(q.get(field), str) or len(q[field].strip()) < 8:
            errs.append(f"{qid}: invalid or too-short '{field}'")
    if q.get("bossKey") not in valid_boss_keys:
        errs.append(f"{qid}: unknown bossKey={q.get('bossKey')!r}")
    if q.get("audioId") not in valid_audio_ids:
        errs.append(f"{qid}: unknown audioId={q.get('audioId')!r}")

    opts = q.get("opts")
    req_sel = int(q.get("requiredSelections", 1))
    if not isinstance(opts, list) or not (3 <= len(opts) <= 5):
        errs.append(f"{qid}: 'opts' must have 3-5 items")
    else:
        correct_count = sum(1 for o in opts if o.get("ok") is True)
        if correct_count != req_sel:
            errs.append(f"{qid}: has {correct_count} correct options, expected requiredSelections={req_sel}")
        for idx, o in enumerate(opts):
            if not isinstance(o.get("t"), str) or not o["t"].strip():
                errs.append(f"{qid}.opts[{idx}]: empty option text 't'")
            if o.get("ok") is not True and (not isinstance(o.get("why"), str) or len(o.get("why", "").strip()) < 5):
                errs.append(f"{qid}.opts[{idx}]: wrong distractor missing 'why' explanation")
    return errs


def cmd_validate(args: argparse.Namespace) -> int:
    pack = load_json(Path(args.pack))
    valid_boss_keys = {b["bossKey"] for b in pack.get("bossRoster", [])}
    valid_audio_ids = {
        ls["audioId"]
        for b in pack.get("briefings", {}).values()
        for ls in b.get("lessons", [])
    }

    errors: list[str] = []
    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    terr_counts: Counter[str] = Counter()

    for q in pack.get("questions", []):
        qid = q.get("id", "")
        if qid in seen_ids:
            errors.append(f"Duplicate question id: {qid}")
        seen_ids.add(qid)
        errors.extend(validate_question_obj(q, valid_boss_keys, valid_audio_ids))
        sec_counts[int(q.get("sectionNumber", 0))] += 1
        terr_counts[str(q.get("terr", ""))] += 1

    total = len(pack.get("questions", []))
    print(f"Pack: {pack.get('packId')} v{pack.get('examVersion')} (updatedAt={pack.get('updatedAt')})")
    print(f"Questions: {total} | Briefings: {len(valid_audio_ids)} | Bosses: {len(valid_boss_keys)}")
    print("Section distribution vs Official Weights (30% / 35% / 20% / 15%):")
    official_w = {1: 30, 2: 35, 3: 20, 4: 15}
    for sec in (1, 2, 3, 4):
        cnt = sec_counts[sec]
        pct = (cnt / total * 100.0) if total else 0.0
        delta = pct - official_w[sec]
        print(f"  Seção {sec}: {cnt:2d} questões ({pct:5.1f}% vs alvo {official_w[sec]}%, delta {delta:+5.1f}%)")
    print("Territory counts:", dict(sorted(terr_counts.items())))

    if errors:
        print(f"\nVALIDATION FAILED ({len(errors)} issues):", file=sys.stderr)
        for e in errors[:40]:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("\nVALIDATION PASSED: 0 schema or reference errors.")
    return 0


def build_question_audit_prompt(
    batch: list[dict[str, Any]],
    flagged_map: dict[str, Any],
    legacy_map: dict[str, list[str]],
) -> str:
    compact = []
    for q in batch:
        compact.append({
            "id": q["id"],
            "terr": q["terr"],
            "sectionNumber": q["sectionNumber"],
            "requiredSelections": q.get("requiredSelections", 1),
            "prompt": q["prompt"],
            "hint": q["hint"],
            "exp": q["exp"],
            "relic": q["relic"],
            "opts": [{"id": o["id"], "t": o["t"], "ok": o["ok"], "why": o.get("why", "")} for o in q["opts"]],
            "playerFlagged": flagged_map.get(q["id"]),
            "legacyTermsPreDetected": legacy_map.get(q["id"], []),
        })

    return (
        "Audite o lote abaixo de questões do simulado **Google Cloud Generative AI Leader (2026)**.\n"
        "REGRAS IMPORTANTES:\n"
        "1. Retorne APENAS as questões que realmente precisam de atualização (não inclua questões que já estão 100% atualizadas e corretas).\n"
        "2. Se uma questão usa `Vertex AI`, `Vertex AI Studio`, `Vertex AI Search`, `Agentspace`, `NotebookLM`, `PaLM`, `Duet AI` ou `Dialogflow` no enunciado, opções, explicação ou relíquia:\n"
        "   - Atualize para a nomenclatura oficial 2026 (`Gemini Enterprise Agent Platform` / `Agent Platform`, `Agent Studio`, `Agent Search`, `Gemini Enterprise`, `Gemini Notebook`, `Customer Engagement Suite`).\n"
        "   - SEMPRE cite o nome anterior entre parênteses na primeira ocorrência útil ou na explicação (ex.: `Gemini Enterprise Agent Platform (antigo Vertex AI)` ou `Gemini Notebook (antigo NotebookLM)`) para que o aluno reconheça ambos os nomes na prova!\n"
        "   - Se `PaLM` aparecer como distrator obsoleto ou referência ultrapassada, modernize para um distrator/referência coerente com 2026 (ex.: Gemma, Imagen, Veo ou explicação clara).\n"
        "3. Preserve o `id`, `requiredSelections`, a estrutura exata das opções `opts` (mesmo número de opções, mantendo `id`, `ok` coerente e `why` didático em todos os distratores errados).\n"
        "4. Retorne um JSON estrito no formato:\n"
        "{\n"
        '  "updates": [\n'
        "    {\n"
        '      "id": "q9",\n'
        '      "severity": "high" | "medium" | "low",\n'
        '      "category": "product_rename" | "factual_drift" | "clarity",\n'
        '      "reason": "Explicação concisa em PT-BR do que mudou e por que importa para a prova 2026.",\n'
        '      "after": {\n'
        '        "prompt": "...",\n'
        '        "hint": "...",\n'
        '        "exp": "...",\n'
        '        "relic": "...",\n'
        '        "opts": [{"id": "a", "t": "...", "ok": true}, {"id": "b", "t": "...", "ok": false, "why": "..."}]\n'
        "      }\n"
        "    }\n"
        "  ]\n"
        "}\n\n"
        f"LOTE ({len(compact)} questões):\n"
        + json.dumps(compact, ensure_ascii=False, indent=2)
    )


def build_briefing_audit_prompt(briefings: dict[str, Any]) -> str:
    items = []
    for terr, b in briefings.items():
        for ls in b["lessons"]:
            items.append({
                "terr": terr,
                "audioId": ls["audioId"],
                "tabLabel": ls["tabLabel"],
                "headline": ls["headline"],
                "script": ls["script"],
                "rule": ls["rule"],
                "legacyTermsPreDetected": find_legacy_terms(ls),
            })

    return (
        "Audite os 14 briefings narrados pelo **Mestre Orion** abaixo à luz da referência oficial 2026 do exame Google Cloud Generative AI Leader.\n"
        "REGRAS IMPORTANTES:\n"
        "1. Cada edição de `script` exige regravação de MP3 no ElevenLabs; portanto, SÓ proponha edição para aulas que realmente contêm nomes de produtos renomeados em 2026 (como `Vertex AI` ou `NotebookLM`) ou omissão crítica de nome 2026.\n"
        "2. Mantenha o tom épico, breve e narrável do Mestre Orion (aprox. 25–40 palavras por `script`, com pausas naturais `...`), citando o novo nome 2026 e mencionando o antigo para fixação na prova (ex.: `Gemini Notebook, o antigo NotebookLM` ou `Agent Platform, a evolução da Vertex AI`).\n"
        "3. Retorne JSON estrito:\n"
        "{\n"
        '  "briefingUpdates": [\n'
        "    {\n"
        '      "terr": "rag_embasamento",\n'
        '      "audioId": "s4-notebooklm",\n'
        '      "severity": "high" | "medium",\n'
        '      "reason": "...",\n'
        '      "after": {\n'
        '        "tabLabel": "...",\n'
        '        "headline": "...",\n'
        '        "script": "...",\n'
        '        "rule": "..."\n'
        "      }\n"
        "    }\n"
        "  ]\n"
        "}\n\n"
        f"BRIEFINGS ({len(items)} aulas):\n"
        + json.dumps(items, ensure_ascii=False, indent=2)
    )


def build_gap_analysis_prompt(pack: dict[str, Any]) -> str:
    sec_counts = Counter(q["sectionNumber"] for q in pack["questions"])
    terr_counts = Counter(q["terr"] for q in pack["questions"])
    existing_summaries = [
        f"{q['id']} [{q['terr']}/S{q['sectionNumber']}]: {q['prompt'][:110]}"
        for q in pack["questions"]
    ]
    boss_map = {
        "fundamentos": ["boss_q3", "boss_q39"],
        "modelos": ["boss_q11", "boss_q5"],
        "prompts_workspace": ["boss_q78"],
        "rag_embasamento": ["boss_q10", "boss_q7"],
        "agentes": ["boss_q4"],
        "cloud_mlops": ["boss_q9"],
        "etica_seguranca": ["boss_q1"],
    }
    audio_map = {
        terr: [ls["audioId"] for ls in b["lessons"]]
        for terr, b in pack["briefings"].items()
    }
    next_id_num = max(
        (int(m.group(1)) for q in pack["questions"] if (m := re.match(r"^q(\d+)$", q["id"]))),
        default=len(pack["questions"]),
    ) + 1

    return (
        "Faça uma análise de lacunas (Syllabus Gap Analysis) do banco atual de 88 questões frente ao Guia Oficial 2026 do **Google Cloud Generative AI Leader**.\n"
        f"Distribuição atual por seção: {dict(sec_counts)} (alvos oficiais: S1=30%, S2=35%, S3=20%, S4=15%).\n"
        f"Distribuição por território: {dict(terr_counts)}.\n"
        "Note que **Seção 4 (etica_seguranca)** tem apenas 8 questões (9,1% vs 15% da prova) e há lacunas explícitas em novidades 2026: "
        "`Model Armor`, `Gemini Enterprise (vs Agent Platform)`, `Agent Studio vs Google AI Studio`, `Agent Search`, `Customer Engagement Suite`, `AI Hypercomputer`, `Edge AI (LiteRT + Gemini Nano)`, e `Anonimização vs Pseudonimização`.\n\n"
        f"Crie exatamente **8 novas questões** inéditas em estilo cenário executivo de prova oficial (IDs sequenciais a partir de `q{next_id_num}` até `q{next_id_num + 7}`), sendo pelo menos **4 na Seção 4 (`etica_seguranca`)** e **4 na Seção 2/1 (`cloud_mlops`, `agentes`, `modelos`)**.\n"
        f"Valores válidos de `bossKey` por território: {json.dumps(boss_map)}\n"
        f"Valores válidos de `audioId` por território: {json.dumps(audio_map)}\n"
        "Retorne JSON estrito:\n"
        "{\n"
        '  "gapSummary": ["Resumo curto de cada lacuna identificada no banco atual"],\n'
        '  "newQuestions": [\n'
        "    {\n"
        '      "id": "q89",\n'
        '      "terr": "etica_seguranca",\n'
        '      "sectionNumber": 4,\n'
        '      "severity": "high",\n'
        '      "category": "new_syllabus_gap",\n'
        '      "reason": "Por que esta nova questão fecha uma lacuna importante do exame 2026",\n'
        '      "question": {\n'
        '        "id": "q89",\n'
        '        "terr": "etica_seguranca",\n'
        '        "sectionNumber": 4,\n'
        '        "dept": "SEÇÃO 4 · IA RESPONSÁVEL & SAIF",\n'
        '        "primary": "ethics",\n'
        '        "secondary": "accuracy",\n'
        '        "weapon": "trebuchet",\n'
        '        "sig": "shield",\n'
        '        "move": "Escudo Model Armor Ativo",\n'
        '        "audioId": "s7-saif-security",\n'
        '        "audioTitle": "Framework de IA Segura (SAIF)",\n'
        '        "bossKey": "boss_q1",\n'
        '        "enemy": {"name": "Invasor de Prompts", "role": "Sabotador de Contexto", "kind": "archon", "col": "#14b8a6"},\n'
        '        "requiredSelections": 1,\n'
        '        "prompt": "Cenário executivo claro e realista em PT-BR...",\n'
        '        "hint": "Dica tática curta sem entregar a letra...",\n'
        '        "exp": "Explicação pedagógica completa em PT-BR...",\n'
        '        "relic": "Regra de bolso memorável para a prova...",\n'
        '        "relicTitle": "Título curto da relíquia",\n'
        '        "opts": [\n'
        '          {"id": "a", "t": "...", "ok": true},\n'
        '          {"id": "b", "t": "...", "ok": false, "why": "Motivo claro do erro..."},\n'
        '          {"id": "c", "t": "...", "ok": false, "why": "Motivo claro do erro..."},\n'
        '          {"id": "d", "t": "...", "ok": false, "why": "Motivo claro do erro..."}\n'
        "        ],\n"
        '        "tags": ["model_armor", "etica_seguranca", "section_4"],\n'
        '        "status": "proposed"\n'
        "      }\n"
        "    }\n"
        "  ]\n"
        "}\n\n"
        "BANCO ATUAL (resumo dos 88 enunciados para não repetir):\n"
        + "\n".join(existing_summaries)
    )


def render_markdown_report(
    pack: dict[str, Any],
    proposals: dict[str, Any],
    pre_scan_counts: dict[str, int],
) -> str:
    q_by_id = {q["id"]: q for q in pack["questions"]}
    q_updates = proposals["questionUpdates"]
    b_updates = proposals["briefingUpdates"]
    new_qs = proposals["newQuestions"]
    sev_counts = Counter(item["severity"] for item in q_updates)
    cat_counts = Counter(item["category"] for item in q_updates)
    sec_counts = Counter(q["sectionNumber"] for q in pack["questions"])
    total_q = len(pack["questions"])

    lines: list[str] = [
        f"# Relatório de Auditoria 2026 — {pack['certName']} (`v{pack['examVersion']}`)",
        "",
        f"- **Data da auditoria:** `{proposals['generatedAt']}`",
        f"- **Modelo auditor:** `{proposals['model']}`",
        f"- **Referência utilizada:** `{proposals['referenceSource']}`",
        f"- **Banco auditado:** `{total_q}` questões + `{sum(len(b['lessons']) for b in pack['briefings'].values())}` briefings narrados do Mestre Orion",
        f"- **Status:** **STAGING (Revisão Humana Obrigatória)** — nenhuma alteração foi aplicada automaticamente em `content/gail-pack.json`.",
        "",
        "---",
        "",
        "## 1. Resumo Executivo",
        "",
        "| Métrica | Quantidade | Observação |",
        "|---|---:|---|",
        f"| Questões existentes propostas para revisão | **{len(q_updates)}** / {total_q} | Alta: **{sev_counts['high']}** · Média: **{sev_counts['medium']}** · Baixa: **{sev_counts['low']}** |",
        f"| Por categoria | — | Renomeação 2026: **{cat_counts['product_rename']}** · Deriva Factual: **{cat_counts['factual_drift']}** · Clareza: **{cat_counts['clarity']}** |",
        f"| Briefings do Mestre Orion afetados | **{len(b_updates)}** / 14 | Apenas os MP3s listados abaixo precisariam de regravação incremental |",
        f"| Novas questões propostas (lacunas 2026) | **{len(new_qs)}** | Reforçam Seção 4 (Ética/SAIF/Model Armor) e novidades 2026 da Seção 2 |",
        "",
        "### Pré-varredura Determinística de Termos Legados (Antes da Revisão)",
        "",
        "| Termo Legado Detectado | Nomenclatura Oficial 2026 | Ocorrências no Banco Atual |",
        "|---|---|---:|",
    ]
    for label, new_name, _ in LEGACY_PATTERNS:
        cnt = pre_scan_counts.get(label, 0)
        if cnt > 0:
            lines.append(f"| `{label}` | **{new_name}** | {cnt} |")

    lines += [
        "",
        "### Cobertura Atual vs. Pesos Oficiais da Prova",
        "",
        "| Seção Oficial | Peso na Prova | Banco Atual | % Atual | Após Novas Questões | % Projetado |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    new_sec_counts = Counter(item["sectionNumber"] for item in new_qs)
    sec_names = {s["sectionNumber"]: s["title"] for s in pack["officialExamSections"]}
    sec_weights = {s["sectionNumber"]: s["weightPercent"] for s in pack["officialExamSections"]}
    projected_total = total_q + len(new_qs)
    for sec in (1, 2, 3, 4):
        cur = sec_counts[sec]
        proj = cur + new_sec_counts[sec]
        lines.append(
            f"| Seção {sec} — {sec_names.get(sec, '')} | ~{sec_weights.get(sec, 0)}% | "
            f"{cur} | {cur / total_q * 100:.1f}% | {proj} | {proj / projected_total * 100:.1f}% |"
        )

    if proposals.get("gapSummary"):
        lines += ["", "### Lacunas 2026 Identificadas", ""]
        for g in proposals["gapSummary"]:
            lines.append(f"- {g}")

    lines += [
        "",
        "---",
        "",
        f"## 2. Briefings do Mestre Orion com Termos Desatualizados ({len(b_updates)} de 14)",
        "",
        "> O restante das 14 aulas **não** precisa ser regravado — o `diff-voice` garante custo mínimo no ElevenLabs.",
        "",
    ]
    if not b_updates:
        lines.append("_Nenhum briefing precisa de alteração._")
    else:
        for bu in b_updates:
            lines += [
                f"### `{bu['audioId']}` ({bu['terr']}) — Severidade: `{bu['severity'].upper()}`",
                f"- **Motivo:** {bu['reason']}",
                f"- **Antes (`script`):** {bu['before']['script']}",
                f"- **Depois (`script`):** {bu['after']['script']}",
                f"- **Nova Regra de Ouro:** {bu['after']['rule']}",
                "",
            ]

    lines += [
        "---",
        "",
        f"## 3. Questões Existentes Propostas para Atualização ({len(q_updates)})",
        "",
    ]
    sev_order = {"high": 0, "medium": 1, "low": 2}
    for item in sorted(q_updates, key=lambda x: (sev_order.get(x["severity"], 9), x["id"])):
        qid = item["id"]
        orig = q_by_id.get(qid, {})
        legacy_tags = ", ".join(f"`{t}`" for t in item.get("legacyTermsFound", [])) or "—"
        lines += [
            f"### `{qid.upper()}` — `{item['severity'].upper()}` · `{item['category']}` ({orig.get('terr', '')} / Seção {orig.get('sectionNumber', '')})",
            f"- **Termos legados detectados:** {legacy_tags}",
            f"- **Diagnóstico:** {item['reason']}",
            f"- **Enunciado (Antes):** {item['before']['prompt']}",
            f"- **Enunciado (Depois):** {item['after']['prompt']}",
            f"- **Relíquia (Depois):** {item['after']['relic']}",
            "",
        ]

    lines += [
        "---",
        "",
        f"## 4. Novas Questões Propostas para Lacunas 2026 ({len(new_qs)})",
        "",
    ]
    for item in new_qs:
        q = item["question"]
        correct_opts = [o["t"] for o in q["opts"] if o.get("ok")]
        lines += [
            f"### `{q['id'].upper()}` — Seção {q['sectionNumber']} (`{q['terr']}`)",
            f"- **Lacuna coberta:** {item['reason']}",
            f"- **Enunciado:** {q['prompt']}",
            f"- **Gabarito:** {' ; '.join(correct_opts)}",
            f"- **Relíquia:** {q['relic']}",
            "",
        ]

    lines += [
        "---",
        "",
        "## 5. Como Revisar e Aplicar as Atualizações (Fluxo Seguro)",
        "",
        "1. Abra `content/proposed_updates.json` e marque `\"approved\": true` nos itens que deseja aceitar (ou use `--all` para aprovar o lote inteiro após revisão).",
        "2. Teste sem alterar arquivos (`--dry-run`):",
        "   ```bash",
        "   python3 scripts/audit_and_update_exam.py apply --dry-run",
        "   ```",
        "3. Aplique as alterações aprovadas no pacote oficial (`content/gail-pack.json`):",
        "   ```bash",
        "   python3 scripts/audit_and_update_exam.py apply",
        "   ```",
        "4. Verifique quais MP3s do Mestre Orion mudaram (e opcionalmente regrave apenas eles com `--regen`):",
        "   ```bash",
        "   python3 scripts/audit_and_update_exam.py diff-voice",
        "   ```",
        "5. Recompile o jogo standalone atualizado:",
        "   ```bash",
        "   python3 scripts/build_gail_empires.py",
        "   ```",
        "",
    ]
    return "\n".join(lines)


def cmd_audit(args: argparse.Namespace) -> int:
    pack = load_json(Path(args.pack))
    guide_path = Path(args.guide) if args.guide else REF_PATH
    guide_text = read_guide_text(guide_path)

    flagged_map: dict[str, Any] = {}
    if args.flags:
        raw_flags = load_json(Path(args.flags))
        if isinstance(raw_flags, dict) and "flaggedQuestions" in raw_flags:
            for entry in raw_flags["flaggedQuestions"]:
                if isinstance(entry, dict) and entry.get("id"):
                    flagged_map[entry["id"]] = entry
        elif isinstance(raw_flags, dict):
            flagged_map = raw_flags

    questions: list[dict[str, Any]] = pack["questions"]
    valid_boss_keys = {b["bossKey"] for b in pack["bossRoster"]}
    valid_audio_ids = {
        ls["audioId"]
        for b in pack["briefings"].values()
        for ls in b["lessons"]
    }

    # Pre-scan legacy terms
    legacy_map: dict[str, list[str]] = {}
    pre_scan_counts: dict[str, int] = Counter()
    for q in questions:
        hits = find_legacy_terms(q)
        if hits:
            legacy_map[q["id"]] = hits
            for h in hits:
                pre_scan_counts[h] += 1
    for b in pack["briefings"].values():
        for ls in b["lessons"]:
            for h in find_legacy_terms(ls):
                pre_scan_counts[h] += 1

    print(f"Starting 2026 GAIL Audit with model={args.model} across {len(questions)} questions + 14 briefings...")
    print(f"Pre-scan found legacy terms in {len(legacy_map)} questions: {dict(pre_scan_counts)}")

    system_prompt = (
        "Você é um auditor sênior de certificações Google Cloud especializado no exame "
        "**Google Cloud Certified: Generative AI Leader (2026)**.\n"
        "Baseie TODA decisão estritamente na referência oficial 2026 fornecida abaixo, sem inventar nomes de produtos:\n\n"
        + guide_text
    )

    # 1) Audit questions in batches
    batch_size = max(5, int(args.batch_size))
    q_by_id = {q["id"]: q for q in questions}
    question_updates: list[dict[str, Any]] = []
    total_batches = (len(questions) + batch_size - 1) // batch_size

    for b_idx in range(total_batches):
        batch = questions[b_idx * batch_size : (b_idx + 1) * batch_size]
        ids_label = f"{batch[0]['id']}..{batch[-1]['id']}"
        print(f"  [Batch {b_idx + 1}/{total_batches}] Auditing {len(batch)} questions ({ids_label})...")
        user_prompt = build_question_audit_prompt(batch, flagged_map, legacy_map)
        resp = call_gemini_json(system_prompt, user_prompt, model=args.model, temperature=0.1)
        for upd in resp.get("updates", []):
            qid = upd.get("id")
            if qid not in q_by_id or not isinstance(upd.get("after"), dict):
                continue
            orig = q_by_id[qid]
            after = upd["after"]
            # Merge & validate proposed question structure before accepting into staging
            candidate = dict(orig)
            for k in ("prompt", "hint", "exp", "relic", "opts"):
                if k in after and after[k]:
                    candidate[k] = after[k]
            val_errs = validate_question_obj(candidate, valid_boss_keys, valid_audio_ids)
            if val_errs:
                print(f"    [warn] Skipping malformed proposal for {qid}: {val_errs[:2]}", file=sys.stderr)
                continue
            # Ensure actual difference exists
            before_slice = {k: orig[k] for k in ("prompt", "hint", "exp", "relic", "opts")}
            after_slice = {k: candidate[k] for k in ("prompt", "hint", "exp", "relic", "opts")}
            if before_slice == after_slice:
                continue
            question_updates.append({
                "id": qid,
                "terr": orig["terr"],
                "sectionNumber": orig["sectionNumber"],
                "severity": upd.get("severity", "medium") if upd.get("severity") in ("high", "medium", "low") else "medium",
                "category": upd.get("category", "product_rename"),
                "reason": upd.get("reason", "Atualização de nomenclatura/alinhamento 2026."),
                "legacyTermsFound": legacy_map.get(qid, []),
                "playerFlagged": qid in flagged_map,
                "approved": False,
                "before": before_slice,
                "after": after_slice,
            })

    # 2) Audit 14 Mestre Orion briefings
    print("  [Briefings] Auditing 14 Mestre Orion narrated lessons...")
    b_resp = call_gemini_json(
        system_prompt,
        build_briefing_audit_prompt(pack["briefings"]),
        model=args.model,
        temperature=0.15,
    )
    briefing_updates: list[dict[str, Any]] = []
    lesson_lookup = {
        ls["audioId"]: (terr, ls)
        for terr, b in pack["briefings"].items()
        for ls in b["lessons"]
    }
    for bu in b_resp.get("briefingUpdates", []):
        aid = bu.get("audioId")
        if aid not in lesson_lookup or not isinstance(bu.get("after"), dict):
            continue
        terr, orig_ls = lesson_lookup[aid]
        after = bu["after"]
        new_script = str(after.get("script") or orig_ls["script"]).strip()
        new_rule = str(after.get("rule") or orig_ls["rule"]).strip()
        new_headline = str(after.get("headline") or orig_ls["headline"]).strip()
        new_tab = str(after.get("tabLabel") or orig_ls["tabLabel"]).strip()
        if (
            new_script == orig_ls["script"]
            and new_rule == orig_ls["rule"]
            and new_headline == orig_ls["headline"]
        ):
            continue
        briefing_updates.append({
            "terr": terr,
            "audioId": aid,
            "severity": bu.get("severity", "high") if bu.get("severity") in ("high", "medium", "low") else "medium",
            "reason": bu.get("reason", "Atualização de nomenclatura 2026."),
            "needsAudioRegen": sha12(new_script) != orig_ls.get("scriptHash"),
            "approved": False,
            "before": {
                "tabLabel": orig_ls["tabLabel"],
                "headline": orig_ls["headline"],
                "script": orig_ls["script"],
                "rule": orig_ls["rule"],
                "scriptHash": orig_ls.get("scriptHash", sha12(orig_ls["script"])),
            },
            "after": {
                "tabLabel": new_tab,
                "headline": new_headline,
                "script": new_script,
                "rule": new_rule,
                "scriptHash": sha12(new_script),
            },
        })

    # 3) Syllabus gap analysis + new candidate 2026 questions
    print("  [Gap Analysis] Identifying 2026 syllabus gaps & drafting new questions...")
    gap_resp = call_gemini_json(
        system_prompt,
        build_gap_analysis_prompt(pack),
        model=args.model,
        temperature=0.25,
    )
    new_questions: list[dict[str, Any]] = []
    existing_ids = set(q_by_id.keys())
    for item in gap_resp.get("newQuestions", []):
        q = item.get("question")
        if not isinstance(q, dict):
            continue
        qid = q.get("id", "")
        if not qid or qid in existing_ids:
            continue
        # Ensure defaults for non-essential fields
        q.setdefault("requiredSelections", 1)
        q.setdefault("status", "proposed")
        q.setdefault("lastReviewed", dt.date.today().isoformat())
        val_errs = validate_question_obj(q, valid_boss_keys, valid_audio_ids)
        if val_errs:
            print(f"    [warn] Skipping invalid new question {qid}: {val_errs[:2]}", file=sys.stderr)
            continue
        existing_ids.add(qid)
        new_questions.append({
            "id": qid,
            "terr": q["terr"],
            "sectionNumber": q["sectionNumber"],
            "severity": item.get("severity", "high"),
            "category": "new_syllabus_gap",
            "reason": item.get("reason", "Cobertura de novidade do exame 2026."),
            "approved": False,
            "question": q,
        })

    now_iso = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    proposals = {
        "packId": pack["packId"],
        "baseExamVersion": pack["examVersion"],
        "generatedAt": now_iso,
        "model": args.model,
        "referenceSource": str(guide_path.relative_to(ROOT)) if guide_path.is_relative_to(ROOT) else str(guide_path),
        "playerFlagsCount": len(flagged_map),
        "gapSummary": gap_resp.get("gapSummary", []),
        "summary": {
            "totalQuestionsAudited": len(questions),
            "questionUpdatesProposed": len(question_updates),
            "briefingUpdatesProposed": len(briefing_updates),
            "newQuestionsProposed": len(new_questions),
        },
        "questionUpdates": question_updates,
        "briefingUpdates": briefing_updates,
        "newQuestions": new_questions,
    }

    proposed_out = Path(args.out_json)
    report_out = Path(args.out_report)
    save_json(proposed_out, proposals)
    report_md = render_markdown_report(pack, proposals, pre_scan_counts)
    report_out.write_text(report_md, encoding="utf-8")

    print("\n=== AUDIT COMPLETE ===")
    print(f"  Question updates proposed : {len(question_updates)}")
    print(f"  Briefing updates proposed : {len(briefing_updates)}")
    print(f"  New 2026 questions drafted: {len(new_questions)}")
    print(f"  Staging JSON              : {proposed_out}")
    print(f"  Markdown Report           : {report_out}")
    return 0


def bump_version(version: str) -> str:
    m = re.match(r"^(\d{4})\.(\d+)$", version.strip())
    if m:
        return f"{m.group(1)}.{int(m.group(2)) + 1}"
    return f"{version}.1"


def cmd_apply(args: argparse.Namespace) -> int:
    pack_path = Path(args.pack)
    prop_path = Path(args.proposals)
    pack = load_json(pack_path)
    proposals = load_json(prop_path)

    valid_boss_keys = {b["bossKey"] for b in pack["bossRoster"]}
    valid_audio_ids = {
        ls["audioId"]
        for b in pack["briefings"].values()
        for ls in b["lessons"]
    }

    q_by_id = {q["id"]: q for q in pack["questions"]}
    today = dt.date.today().isoformat()

    q_approved = [
        item for item in proposals.get("questionUpdates", [])
        if args.all or item.get("approved") is True
    ]
    b_approved = [
        item for item in proposals.get("briefingUpdates", [])
        if args.all or item.get("approved") is True
    ]
    new_approved = [
        item for item in proposals.get("newQuestions", [])
        if args.all or item.get("approved") is True
    ]

    if not q_approved and not b_approved and not new_approved:
        print(
            "No approved items found in proposed_updates.json.\n"
            "Set \"approved\": true on items you want to accept, or pass --all to approve all proposals."
        )
        return 0

    val_errors: list[str] = []
    # Validate updates before mutating
    for item in q_approved:
        qid = item["id"]
        if qid not in q_by_id:
            val_errors.append(f"Question update targets unknown id: {qid}")
            continue
        merged = dict(q_by_id[qid])
        merged.update(item["after"])
        val_errors.extend(validate_question_obj(merged, valid_boss_keys, valid_audio_ids))

    for item in new_approved:
        q = item["question"]
        if q.get("id") in q_by_id:
            val_errors.append(f"New question id already exists: {q.get('id')}")
        val_errors.extend(validate_question_obj(q, valid_boss_keys, valid_audio_ids))

    if val_errors:
        print(f"APPLY ABORTED ({len(val_errors)} validation errors):", file=sys.stderr)
        for e in val_errors[:30]:
            print(f"  - {e}", file=sys.stderr)
        return 1

    # Apply to in-memory pack
    for item in q_approved:
        q = q_by_id[item["id"]]
        for k in ("prompt", "hint", "exp", "relic", "opts"):
            if k in item["after"]:
                q[k] = item["after"][k]
        q["lastReviewed"] = today
        q["status"] = "verified"

    changed_voice_ids: list[str] = []
    for item in b_approved:
        terr = item["terr"]
        aid = item["audioId"]
        for ls in pack["briefings"].get(terr, {}).get("lessons", []):
            if ls["audioId"] == aid:
                for k in ("tabLabel", "headline", "script", "rule"):
                    if k in item["after"]:
                        ls[k] = item["after"][k]
                new_hash = sha12(ls["script"])
                if new_hash != ls.get("scriptHash"):
                    changed_voice_ids.append(aid)
                ls["scriptHash"] = new_hash

    for item in new_approved:
        q = dict(item["question"])
        q["status"] = "verified"
        q["lastReviewed"] = today
        pack["questions"].append(q)

    old_ver = pack["examVersion"]
    new_ver = bump_version(old_ver)
    pack["examVersion"] = new_ver
    pack["updatedAt"] = today

    print(f"{'[DRY RUN] ' if args.dry_run else ''}Apply summary ({old_ver} -> {new_ver}):")
    print(f"  Questions updated : {len(q_approved)}")
    print(f"  New questions added: {len(new_approved)} (total now: {len(pack['questions'])})")
    print(f"  Briefings updated : {len(b_approved)} (voice MP3s changed: {changed_voice_ids or 'none'})")

    if not args.dry_run:
        save_json(pack_path, pack)
        print(f"Saved updated pack -> {pack_path}")
        if changed_voice_ids:
            print("Next step: run `python3 scripts/audit_and_update_exam.py diff-voice` to review/regenerate only changed MP3s.")
        print("Then rebuild the game with: `python3 scripts/build_gail_empires.py`")
    return 0


def cmd_diff_voice(args: argparse.Namespace) -> int:
    pack = load_json(Path(args.pack))
    manifest_path = Path(args.manifest)
    manifest = load_json(manifest_path) if manifest_path.exists() else {}

    stale: list[dict[str, str]] = []
    up_to_date = 0
    for terr, b in pack.get("briefings", {}).items():
        for ls in b.get("lessons", []):
            aid = ls["audioId"]
            cur_hash = sha12(ls["script"])
            rec = manifest.get(aid, {})
            audio_file = rec.get("audioFile", f"public/audio/schedar/{aid}.mp3")
            if rec.get("scriptHash") != cur_hash or not (ROOT / audio_file).exists():
                stale.append({
                    "audioId": aid,
                    "terr": terr,
                    "headline": ls["headline"],
                    "audioFile": audio_file,
                    "oldHash": rec.get("scriptHash", "<none>"),
                    "newHash": cur_hash,
                    "script": ls["script"],
                })
            else:
                up_to_date += 1

    print(f"Voice Diff: {up_to_date} MP3s up-to-date, {len(stale)} MP3s need re-recording.")
    for item in stale:
        print(f"  - {item['audioId']} ({item['terr']}): {item['oldHash']} -> {item['newHash']} [{item['audioFile']}]")

    if not stale or not args.regen:
        if stale and not args.regen:
            print("\nRun with `--regen` (and ELEVENLABS_API_KEY set) to re-record ONLY these MP3s.")
        return 0

    el_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not el_key:
        print("ERROR: ELEVENLABS_API_KEY is not set; cannot regenerate audio.", file=sys.stderr)
        return 1

    voice_id = args.voice_id or os.environ.get("ELEVENLABS_VOICE_ID", "pNInz6obpgDQGcFmaJgB")
    today = dt.date.today().isoformat()
    for item in stale:
        out_file = ROOT / item["audioFile"]
        print(f"  Regenerating {item['audioId']} -> {out_file} ...")
        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        payload = json.dumps({
            "text": item["script"],
            "model_id": "eleven_multilingual_v2",
            "voice_settings": {"stability": 0.55, "similarity_boost": 0.78, "style": 0.35},
        }).encode("utf-8")
        req = urllib.request.Request(
            url,
            data=payload,
            headers={
                "xi-api-key": el_key,
                "Content-Type": "application/json",
                "Accept": "audio/mpeg",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            audio_bytes = resp.read()
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_bytes(audio_bytes)
        manifest[item["audioId"]] = {
            "audioFile": item["audioFile"],
            "terr": item["terr"],
            "headline": item["headline"],
            "scriptHash": item["newHash"],
            "updatedAt": today,
        }
        print(f"    Saved {len(audio_bytes) / 1024:.1f} KB")

    save_json(manifest_path, manifest)
    print(f"Updated voice manifest -> {manifest_path}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="GAIL Empires AI Exam Auditor & Updater (Bloco B)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_val = sub.add_parser("validate", help="Validate content/gail-pack.json schema & section coverage")
    p_val.add_argument("--pack", default=str(PACK_PATH))
    p_val.set_defaults(func=cmd_validate)

    p_aud = sub.add_parser("audit", help="Audit all questions + briefings with Gemini against 2026 guide")
    p_aud.add_argument("--pack", default=str(PACK_PATH))
    p_aud.add_argument("--guide", default=None, help="Optional .md/.txt/.pdf exam guide (defaults to content/exam_reference_2026.md)")
    p_aud.add_argument("--flags", default=None, help="Optional player-exported JSON of flagged questions from the game Codex")
    p_aud.add_argument("--model", default=DEFAULT_MODEL)
    p_aud.add_argument("--batch-size", type=int, default=15)
    p_aud.add_argument("--out-json", default=str(PROPOSED_PATH))
    p_aud.add_argument("--out-report", default=str(REPORT_PATH))
    p_aud.set_defaults(func=cmd_audit)

    p_app = sub.add_parser("apply", help="Apply approved updates from proposed_updates.json to gail-pack.json")
    p_app.add_argument("--pack", default=str(PACK_PATH))
    p_app.add_argument("--proposals", default=str(PROPOSED_PATH))
    p_app.add_argument("--all", action="store_true", help="Approve and apply ALL proposals in proposed_updates.json")
    p_app.add_argument("--dry-run", action="store_true", help="Validate and preview apply without writing files")
    p_app.set_defaults(func=cmd_apply)

    p_voc = sub.add_parser("diff-voice", help="Detect (and optionally regenerate) ONLY modified Mestre Orion MP3s")
    p_voc.add_argument("--pack", default=str(PACK_PATH))
    p_voc.add_argument("--manifest", default=str(MANIFEST_PATH))
    p_voc.add_argument("--regen", action="store_true", help="Regenerate stale MP3s via ElevenLabs API")
    p_voc.add_argument("--voice-id", default=None)
    p_voc.set_defaults(func=cmd_diff_voice)

    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
