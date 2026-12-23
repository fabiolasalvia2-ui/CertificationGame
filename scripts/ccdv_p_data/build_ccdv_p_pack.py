#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/ccdv_p-pack.json
for Anthropic Claude Certified Developer – Professional (CCDV-P, Exam Guide v1.0 Nov/Dec 2026).
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lessons_data import BOSS_ROSTER, BRIEFINGS, OFFICIAL_SECTIONS, TERRITORIES
from questions_part1 import QUESTIONS_PART1
from questions_part2 import QUESTIONS_PART2

OUT_PACK = ROOT / "content" / "packs" / "ccdv_p-pack.json"

EXPECTED_TERR_SPECS = {
    "ccdv_p_prod":       (1, 1, 20, "#DC2626", 0.15, 0.27, "arena_ccdv_prod",      "boss_ccdv_p"),
    "ccdv_p_agentes":    (2, 2, 17, "#EA580C", 0.38, 0.27, "arena_ccar_mcp",       "boss_ccar_p"),
    "ccdv_p_obs":        (3, 3, 12, "#38BDF8", 0.61, 0.27, "arena_ccdv_api",       "boss_ccdv_f"),
    "ccdv_p_evals":      (4, 4, 12, "#10B981", 0.84, 0.27, "arena_ccao_qualidade", "boss_ccao_d2"),
    "ccdv_p_seguranca":  (5, 5, 11, "#14B8A6", 0.15, 0.73, "arena_ccao_governanca","boss_ccao_d6"),
    "ccdv_p_incidentes": (6, 6, 10, "#F59E0B", 0.38, 0.73, "arena_ccao_fluxos",    "boss_ccao_d4"),
    "ccdv_p_frota":      (7, 7, 10, "#A855F7", 0.61, 0.73, "arena_ccao_projetos",  "boss_ccao_d5"),
    "ccdv_p_finops":     (8, 8,  8, "#EAB308", 0.84, 0.73, "arena_ccao_modelos",   "boss_ccao_d3"),
}

EXPECTED_SEC_QUOTAS = {1: 12, 2: 10, 3: 7, 4: 7, 5: 7, 6: 6, 7: 6, 8: 5}
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}


def validate_and_write_pack() -> None:
    # 1. Validate 8 official sections & weight sum == 100
    assert len(OFFICIAL_SECTIONS) == 8, f"Expected 8 sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"

    sec_by_num = {}
    for sec in OFFICIAL_SECTIONS:
        snum = sec["sectionNumber"]
        assert snum not in sec_by_num, f"Duplicate sectionNumber {snum}"
        sec_by_num[snum] = sec
        assert sec.get("categoryIds") and len(sec["categoryIds"]) == 1, f"Invalid categoryIds on sec {snum}"
        assert sec.get("accentHex") and sec.get("summary"), f"Missing accentHex/summary on sec {snum}"
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing xpMultiplier on sec {snum}"

    # 2. Validate 8 territories (exact grid coords, arenaKey, col, section alignment)
    assert len(TERRITORIES) == 8, f"Expected 8 territories, found {len(TERRITORIES)}"
    territories = []
    terr_by_id = {}
    for t in TERRITORIES:
        tid = t["id"]
        assert tid in EXPECTED_TERR_SPECS, f"Unexpected territory id {tid}"
        exp_num, exp_sec, exp_w, exp_col, exp_mx, exp_my, exp_arena, _ = EXPECTED_TERR_SPECS[tid]
        assert t["num"] == exp_num, f"{tid}: num={t['num']} != {exp_num}"
        assert t["sectionNumber"] == exp_sec, f"{tid}: sectionNumber={t['sectionNumber']} != {exp_sec}"
        assert sec_by_num[exp_sec]["weightPercent"] == exp_w, f"Sec {exp_sec} weight mismatch"
        assert sec_by_num[exp_sec]["categoryIds"] == [tid], f"Sec {exp_sec} categoryIds mismatch"
        assert t["col"] == exp_col, f"{tid}: col={t['col']} != {exp_col}"
        assert t["mx"] == exp_mx and t["my"] == exp_my, f"{tid}: (mx,my)=({t['mx']},{t['my']}) != ({exp_mx},{exp_my})"
        assert (t["cx"], t["cy"], t["ex"], t["ey"]) == (0.18, 0.56, 0.79, 0.56), f"{tid}: battle coords mismatch"
        assert t.get("arenaKey") == exp_arena, f"{tid}: arenaKey={t.get('arenaKey')} != {exp_arena}"
        for ck in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(t.get(ck), (int, float)), f"{tid}: non-numeric {ck}"
        territories.append(dict(t))
        terr_by_id[tid] = t

    # 3. Validate 8 bosses mapped 1:1 to territories
    assert len(BOSS_ROSTER) == 8, f"Expected 8 bosses, found {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    boss_keys = set()
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in terr_by_id, f"Unknown boss territory {tid}"
        exp_boss = EXPECTED_TERR_SPECS[tid][7]
        assert b["bossKey"] == exp_boss, f"{tid}: bossKey={b['bossKey']} != {exp_boss}"
        assert b["bossKey"] not in boss_keys, f"Duplicate bossKey {b['bossKey']}"
        boss_keys.add(b["bossKey"])
        boss_by_terr[tid] = b["bossKey"]

    # 4. Validate 16 briefings lessons (2 per territory, audioId ccdv_p_d1_1..ccdv_p_d8_2, hintAudioId hint_ccdv_p_*)
    assert set(BRIEFINGS.keys()) == set(terr_by_id.keys()), "BRIEFINGS keys must match TERRITORIES exactly"
    lesson_audio_ids = set()
    lesson_to_terr = {}
    code_lesson_count = 0
    for tid, t in terr_by_id.items():
        br = BRIEFINGS[tid]
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        assert br.get("hintAudioId", "").startswith("hint_ccdv_p_"), f"Invalid hintAudioId on {tid}: {br.get('hintAudioId')}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 2, f"{tid}: expected 2 lessons, found {len(lessons)}"
        sec_num = t["sectionNumber"]
        for idx, les in enumerate(lessons, start=1):
            expected_aid = f"ccdv_p_d{sec_num}_{idx}"
            assert les.get("audioId") == expected_aid, f"{tid} lesson {idx}: audioId={les.get('audioId')} != {expected_aid}"
            assert les.get("tabLabel") and les.get("headline") and les.get("script"), f"Incomplete lesson {expected_aid}"
            assert les.get("realExample") and les.get("examTrap") and les.get("rule"), f"Missing didactic fields on {expected_aid}"
            assert les.get("decisionTable") and len(les["decisionTable"]) >= 3, f"Short decisionTable on {expected_aid}"
            assert les.get("glossaryEn") and len(les["glossaryEn"]) >= 3, f"Short glossaryEn on {expected_aid}"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Missing codeLang on lesson {expected_aid}"
                code_lesson_count += 1
            lesson_audio_ids.add(expected_aid)
            lesson_to_terr[expected_aid] = tid
    assert len(lesson_audio_ids) == 16, f"Expected 16 unique lesson audioIds, found {len(lesson_audio_ids)}"

    # Validate boss audioId references valid lessons
    for b in BOSS_ROSTER:
        assert b["audioId"] in lesson_audio_ids, f"Boss {b['bossKey']} has unknown audioId {b['audioId']}"
        assert lesson_to_terr[b["audioId"]] == b["terr"], f"Boss {b['bossKey']} audioId points to wrong territory"

    # 5. Validate all 60 questions
    questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(questions) == 60, f"Expected 60 CCDV-P questions, found {len(questions)}"

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    opt_ans_dist: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        assert qid == f"ccdv_p_q{idx}", f"Question #{idx} id={qid}, expected ccdv_p_q{idx}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        assert tid in terr_by_id, f"Unknown territory {tid} on {qid}"
        assert q["sectionNumber"] == terr_by_id[tid]["sectionNumber"], f"{qid}: sectionNumber mismatch with terr {tid}"
        assert q["bossKey"] == boss_by_terr[tid], f"{qid}: bossKey={q['bossKey']} != {boss_by_terr[tid]}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert lesson_to_terr[q["audioId"]] == tid, f"{qid}: audioId {q['audioId']} belongs to {lesson_to_terr[q['audioId']]}, not {tid}"
        assert q.get("primary") in VALID_RES_KEYS and q.get("secondary") in VALID_RES_KEYS, f"{qid}: invalid primary/secondary resource key"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), f"Missing hint/exp/relic/relicTitle on {qid}"
        assert q.get("enemy") and q["enemy"].get("name") and q["enemy"].get("kind"), f"Missing enemy metadata on {qid}"

        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req == 2:
            assert len(opts) == 5, f"{qid}: Select TWO question must have 5 options, found {len(opts)}"
            assert "Select TWO" in q["prompt"] or "TWO" in q["prompt"], f"{qid}: missing Select TWO cue in EN prompt"
            assert "DOIS" in q["promptPt"] or "DUAS" in q["promptPt"], f"{qid}: missing DOIS/DUAS cue in PT prompt"
            multi_count += 1
        else:
            assert req == 1 and len(opts) == 4, f"{qid}: single-select must have 4 options, found {len(opts)}"
            opt_ans_dist[ok_opts[0]["id"]] += 1

        seen_opt_ids = set()
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in seen_opt_ids, f"{qid}: duplicate/missing opt id {oid}"
            seen_opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if not o.get("ok"):
                assert o.get("why"), f"{qid} wrong opt {oid} missing Portuguese 'why'"

        sec_counts[q["sectionNumber"]] += 1

    assert multi_count == 5, f"Expected exactly 5 multi-select (Select TWO) questions, found {multi_count}"
    assert code_q_count >= 15, f"Expected >= 15 questions with code/config snippets, found {code_q_count}"
    assert dict(sorted(sec_counts.items())) == EXPECTED_SEC_QUOTAS, (
        f"Section question counts {dict(sorted(sec_counts.items()))} != expected {EXPECTED_SEC_QUOTAS}"
    )

    # Validate anchorQId on bosses
    for b in BOSS_ROSTER:
        assert b.get("anchorQId") in seen_ids, f"Boss {b['bossKey']} anchorQId {b.get('anchorQId')} not in questions"

    quotas = [{"sec": sec, "n": n} for sec, n in sorted(EXPECTED_SEC_QUOTAS.items())]
    assert sum(q["n"] for q in quotas) == 60, "Simulado quotas must sum to 60"

    res_meta = [
        {"key": "ethics",   "icon": "🛡️", "name": "Guardrails & Sec",    "col": "#14B8A6"},
        {"key": "finops",   "icon": "💰", "name": "FinOps & Cache",      "col": "#EAB308"},
        {"key": "velocity", "icon": "⚡", "name": "Resiliência & Frota", "col": "#DC2626"},
        {"key": "accuracy", "icon": "🎯", "name": "Evals & Grounding",   "col": "#10B981"},
    ]
    assert {r["key"] for r in res_meta} == VALID_RES_KEYS, "resMeta keys must match ethics/finops/velocity/accuracy"

    pack = {
        "packId": "ccdv-p-en-pt",
        "certId": "ccdv_p",
        "certCode": "CCDV-P",
        "certName": "Claude Certified Developer – Professional",
        "shortName": "CIDADELA CLAUDE · CCDV-P",
        "provider": "anthropic",
        "providerLabel": "Anthropic",
        "accentHex": "#DC2626",
        "mapArtKey": "archipelago_ccdv",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código Produção",
        "examVersion": "1.0 (Nov/Dez 2026)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Anthropic Claude Certified Developer – Professional (CCDV-P) Official Exam Guide v1.0 (Nov/Dec 2026 · 8 Production Engineering Domains · 70 Items / 60 Scored · 120 min · Passing 720/1000)",
        "passingScore1000": 720,
        "simuladoConfig": {
            "total": 60,
            "durationMin": 120,
            "weightsLabel": "20/17/12/12/11/10/10/8%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Resiliência & Grounding",          "minRatio": 0,    "badge": "Bastião de Produção"},
            {"id": 2, "name": "Era II · Orquestração & Telemetria",       "minRatio": 0.25, "badge": "Núcleo Multi-Agente & OTel"},
            {"id": 3, "name": "Era III · Evals, Guardrails & Incidentes", "minRatio": 0.52, "badge": "Fortaleza Zero-Trust"},
            {"id": 4, "name": "Era IV · Principal Engineer CCDV-P",       "minRatio": 0.78, "badge": "Cidadela de Frota & FinOps"},
        ],
        "resMeta": res_meta,
        "officialExamSections": OFFICIAL_SECTIONS,
        "territories": territories,
        "briefings": BRIEFINGS,
        "bossRoster": BOSS_ROSTER,
        "questions": questions,
    }

    OUT_PACK.parent.mkdir(parents=True, exist_ok=True)
    OUT_PACK.write_text(json.dumps(pack, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(
        f"\nSUCCESS! Validated & wrote {OUT_PACK.relative_to(ROOT)} "
        f"({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Pack: {pack['packId']} | Cert: {pack['certCode']} ({pack['certName']}) | Passing: {pack['passingScore1000']}/1000\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select Select TWO, {code_q_count} with production code/config snippets)\n"
        f"  By Domain: {dict(sorted(sec_counts.items()))} (Simulado quotas: {[q['n'] for q in quotas]})\n"
        f"  Single-select answer balance: {dict(sorted(opt_ans_dist.items()))}\n"
        f"  Lessons: {len(lesson_audio_ids)} ({code_lesson_count} with production code/config snippets)\n"
        f"  Domains/Territories: {len(territories)} (weights sum = {weight_sum}%) | Bosses: {len(BOSS_ROSTER)}"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
