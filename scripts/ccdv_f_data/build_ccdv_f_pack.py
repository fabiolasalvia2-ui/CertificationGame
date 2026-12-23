#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/ccdv_f-pack.json
for the Anthropic Claude Certified Developer – Foundations (CCDV-F, 2026) exam track.
"""

from __future__ import annotations

import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lessons_data import BOSS_ROSTER, BRIEFINGS, OFFICIAL_SECTIONS, TERRITORIES
from questions_part1 import QUESTIONS_PART1
from questions_part2 import QUESTIONS_PART2

OUT_PACK = ROOT / "content" / "packs" / "ccdv_f-pack.json"

# Exact 2x4 archipelago grid coordinates & arenaKeys verified against blueprint
EXPECTED_TERRITORY_SPECS = {
    "ccdv_f_agentes":   (1, 1, "#F97316", 0.15, 0.27, "arena_ccar_mcp",       "boss_ccdv_f"),
    "ccdv_f_api":       (2, 2, "#FB923C", 0.38, 0.27, "arena_ccdv_api",       "boss_ccao_d4"),
    "ccdv_f_code":      (3, 3, "#F59E0B", 0.61, 0.27, "arena_ccao_projetos",  "boss_ccao_d5"),
    "ccdv_f_evals":     (4, 4, "#10B981", 0.84, 0.27, "arena_ccao_qualidade", "boss_ccao_d2"),
    "ccdv_f_modelos":   (5, 5, "#EAB308", 0.15, 0.73, "arena_ccao_modelos",   "boss_ccao_d3"),
    "ccdv_f_prompts":   (6, 6, "#EC4899", 0.38, 0.73, "arena_ccao_prompts",   "boss_ccao_d1"),
    "ccdv_f_seguranca": (7, 7, "#14B8A6", 0.61, 0.73, "arena_ccao_governanca","boss_ccao_d6"),
    "ccdv_f_mcp":       (8, 8, "#38BDF8", 0.84, 0.73, "arena_ccdv_prod",      "boss_ccar_f"),
}

EXPECTED_WEIGHTS = {1: 15, 2: 33, 3: 4, 4: 4, 5: 16, 6: 10, 7: 8, 8: 10}
EXPECTED_QUOTAS = {1: 9, 2: 18, 3: 3, 4: 3, 5: 10, 6: 6, 7: 5, 8: 6}

VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"arrows", "lightning", "monk", "trebuchet"}
VALID_SIGS = {"horn", "lightning", "anvil", "shield", "monk"}


def validate_and_write_pack() -> None:
    # 1. Validate 8 territories & coordinates & arenaKey
    assert len(TERRITORIES) == 8, f"Expected 8 territories, got {len(TERRITORIES)}"
    territories = []
    for t in TERRITORIES:
        tid = t["id"]
        assert tid in EXPECTED_TERRITORY_SPECS, f"Unexpected territory id: {tid}"
        exp_num, exp_sec, exp_col, exp_mx, exp_my, exp_arena, _ = EXPECTED_TERRITORY_SPECS[tid]
        tc = dict(t)
        assert tc["num"] == exp_num, f"{tid}: num={tc['num']}, expected {exp_num}"
        assert tc["sectionNumber"] == exp_sec, f"{tid}: sectionNumber={tc['sectionNumber']}, expected {exp_sec}"
        assert tc["col"] == exp_col, f"{tid}: col={tc['col']}, expected {exp_col}"
        assert abs(tc["mx"] - exp_mx) < 1e-6 and abs(tc["my"] - exp_my) < 1e-6, (
            f"{tid}: coords=({tc['mx']},{tc['my']}), expected ({exp_mx},{exp_my})"
        )
        assert tc["cx"] == 0.18 and tc["cy"] == 0.56 and tc["ex"] == 0.79 and tc["ey"] == 0.56, (
            f"{tid}: combat coords mismatch"
        )
        assert tc.get("arenaKey") == exp_arena, f"{tid}: arenaKey={tc.get('arenaKey')}, expected {exp_arena}"
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on {tid}"
        territories.append(tc)

    # 2. Validate 8 official exam sections & exact weights summing to 100%
    assert len(OFFICIAL_SECTIONS) == 8, f"Expected 8 sections, got {len(OFFICIAL_SECTIONS)}"
    for sec in OFFICIAL_SECTIONS:
        snum = sec["sectionNumber"]
        assert sec["weightPercent"] == EXPECTED_WEIGHTS[snum], (
            f"Section {snum} weight={sec['weightPercent']}, expected {EXPECTED_WEIGHTS[snum]}"
        )
        assert sec.get("categoryIds"), f"Missing categoryIds on section {snum}"
        assert sec.get("accentHex") and sec.get("summary"), f"Missing accentHex/summary on section {snum}"
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing xpMultiplier on section {snum}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"

    # 3. Validate 8 bosses matching territory specs
    assert len(BOSS_ROSTER) == 8, f"Expected 8 bosses, got {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    for b in BOSS_ROSTER:
        tid = b["terr"]
        exp_boss = EXPECTED_TERRITORY_SPECS[tid][6]
        assert b["bossKey"] == exp_boss, f"{tid}: bossKey={b['bossKey']}, expected {exp_boss}"
        assert b.get("sig") in VALID_SIGS, f"Invalid sig {b.get('sig')} on boss {b['bossKey']}"
        boss_by_terr[tid] = b["bossKey"]

    # 4. Validate 16 Portuguese lessons (2 per territory, exact audioIds & hintAudioIds)
    expected_audio_ids = {f"ccdv_f_d{d}_{i}" for d in range(1, 9) for i in (1, 2)}
    found_audio_ids: set[str] = set()
    code_lesson_count = 0
    for t in territories:
        tid = t["id"]
        assert tid in BRIEFINGS, f"Missing briefing for territory {tid}"
        br = BRIEFINGS[tid]
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        assert br.get("hintAudioId", "").startswith("hint_ccdv_f_"), (
            f"hintAudioId on {tid} must start with 'hint_ccdv_f_'"
        )
        lessons = br.get("lessons", [])
        assert len(lessons) == 2, f"Expected 2 lessons on {tid}, got {len(lessons)}"
        for les in lessons:
            aid = les["audioId"]
            assert aid not in found_audio_ids, f"Duplicate lesson audioId: {aid}"
            found_audio_ids.add(aid)
            for req_field in (
                "tabLabel", "headline", "script", "realExample",
                "decisionTable", "glossaryEn", "examTrap", "rule",
            ):
                assert les.get(req_field), f"Lesson {aid} missing {req_field}"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Lesson {aid} has codeSnippet without codeLang"
                code_lesson_count += 1

    assert found_audio_ids == expected_audio_ids, (
        f"Lesson audioIds mismatch: missing={expected_audio_ids - found_audio_ids}, "
        f"extra={found_audio_ids - expected_audio_ids}"
    )

    # 5. Validate all 60 bilingual EN/PT questions (with deterministic option-order balancing)
    rng = random.Random(20261223)
    raw_questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(raw_questions) == 60, f"Expected 60 CCDV-F questions, found {len(raw_questions)}"

    questions = []
    terr_ids = {t["id"] for t in territories}
    terr_to_sec = {t["id"]: t["sectionNumber"] for t in territories}
    expected_qids = {f"ccdv_f_q{i}" for i in range(1, 61)}
    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    opt_pos_counts: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for raw_q in raw_questions:
        q = dict(raw_q)
        qid = q["id"]
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)
        assert q["terr"] in terr_ids, f"Unknown territory {q['terr']} on {qid}"
        assert q["sectionNumber"] == terr_to_sec[q["terr"]], (
            f"{qid}: sectionNumber {q['sectionNumber']} != territory section {terr_to_sec[q['terr']]}"
        )
        assert q["bossKey"] == boss_by_terr[q["terr"]], (
            f"{qid}: bossKey {q['bossKey']} != expected {boss_by_terr[q['terr']]}"
        )
        assert q["audioId"] in found_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q.get("primary") in VALID_RES_KEYS, f"Invalid primary meter on {qid}"
        assert q.get("secondary") in VALID_RES_KEYS, f"Invalid secondary meter on {qid}"
        assert q.get("weapon") in VALID_WEAPONS, f"Invalid weapon on {qid}"
        assert q.get("sig") in VALID_SIGS, f"Invalid sig on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), (
            f"Missing hint/exp/relic/relicTitle on {qid}"
        )
        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        shuffled_opts = [dict(o) for o in q.get("opts", [])]
        assert len(shuffled_opts) >= 4, f"{qid}: expected >= 4 options, got {len(shuffled_opts)}"
        rng.shuffle(shuffled_opts)
        letters = "abcde"
        opts = []
        for idx, o in enumerate(shuffled_opts):
            o["id"] = letters[idx]
            opts.append(o)
        q["opts"] = opts

        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
            assert "TWO" in q["prompt"].upper() or "DOIS" in q["promptPt"].upper() or "DUAS" in q["promptPt"].upper(), (
                f"{qid}: multi-select prompt should state Select TWO"
            )
        for o in opts:
            assert o.get("id") and o.get("t") and o.get("tPt"), f"{qid} opt missing id/EN/PT text"
            if o.get("ok"):
                opt_pos_counts[o["id"]] += 1
            else:
                assert o.get("why"), f"{qid} wrong opt {o.get('id')} missing Portuguese 'why'"
        sec_counts[q["sectionNumber"]] += 1
        questions.append(q)

    assert seen_ids == expected_qids, (
        f"Question IDs mismatch: missing={expected_qids - seen_ids}, extra={seen_ids - expected_qids}"
    )
    assert multi_count == 5, f"Expected 5 multi-select questions, found {multi_count}"
    assert code_q_count >= 16, f"Expected >= 16 code-snippet questions, found {code_q_count}"

    # Verify exact blueprint quotas
    for sec_num, exp_n in EXPECTED_QUOTAS.items():
        assert sec_counts[sec_num] == exp_n, (
            f"Domain {sec_num}: expected {exp_n} questions, found {sec_counts[sec_num]}"
        )

    quotas = [{"sec": sec_num, "n": EXPECTED_QUOTAS[sec_num]} for sec_num in range(1, 9)]
    assert sum(item["n"] for item in quotas) == 60, "Simulado quotas must sum to 60"

    # Also ensure every BOSS_ROSTER anchorQId exists
    for b in BOSS_ROSTER:
        assert b["anchorQId"] in seen_ids, f"Unknown anchorQId {b['anchorQId']} on boss {b['bossKey']}"

    pack = {
        "packId": "ccdv-f-en-pt",
        "certId": "ccdv_f",
        "certCode": "CCDV-F",
        "certName": "Claude Certified Developer – Foundations",
        "shortName": "FORJA CLAUDE · CCDV-F",
        "provider": "anthropic",
        "providerLabel": "Anthropic",
        "accentHex": "#F97316",
        "mapArtKey": "archipelago_ccdv",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código Python/TS/JSON",
        "examVersion": "2026 (Official Exam Guide)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Anthropic Claude Certified Developer – Foundations (CCDV-F) Official Exam Guide 2026 · 8 Domains · 60 Scored Items · 120 min · 720/1000",
        "passingScore1000": 720,
        "simuladoConfig": {
            "total": 60,
            "durationMin": 120,
            "weightsLabel": "15/33/4/4/16/10/8/10%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Messages API & Loops", "minRatio": 0, "badge": "Forja SDK & Streaming"},
            {"id": 2, "name": "Era II · Batches, Cache & Tiers", "minRatio": 0.25, "badge": "Observatório FinOps"},
            {"id": 3, "name": "Era III · Contexto, Hooks & MCP", "minRatio": 0.52, "badge": "Porto MCP & Segurança"},
            {"id": 4, "name": "Era IV · Mestre CCDV-F Anthropic", "minRatio": 0.78, "badge": "Maravilha Claude Dev"},
        ],
        "resMeta": [
            {"key": "ethics",   "icon": "🛡️", "name": "Segurança & Hooks", "col": "#14b8a6"},
            {"key": "finops",   "icon": "💰", "name": "Tokens & Cache",    "col": "#eab308"},
            {"key": "velocity", "icon": "⚡", "name": "API & Latência",    "col": "#f97316"},
            {"key": "accuracy", "icon": "🎯", "name": "Confiabilidade",    "col": "#38bdf8"},
        ],
        "officialExamSections": OFFICIAL_SECTIONS,
        "territories": territories,
        "briefings": BRIEFINGS,
        "bossRoster": BOSS_ROSTER,
        "questions": questions,
    }

    OUT_PACK.parent.mkdir(parents=True, exist_ok=True)
    OUT_PACK.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"ALL ASSERTIONS PASSED! Wrote {OUT_PACK.relative_to(ROOT)} "
        f"({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with Python/TS/JSON/Bash code)\n"
        f"  By Domain: {dict(sorted(sec_counts.items()))}\n"
        f"  Correct Option Distribution: {dict(sorted(opt_pos_counts.items()))}\n"
        f"  Lessons: {len(found_audio_ids)} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Weights Sum: {weight_sum}%"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
