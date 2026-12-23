#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile, strictly validate, and package content/packs/ccar_f-pack.json
for Claude Certified Architect – Foundations (CCAR-F, Official Exam Guide v1.2, Effective Dec 2026).

Strictly touches ONLY content/packs/ccar_f-pack.json.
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

OUT_PACK = ROOT / "content" / "packs" / "ccar_f-pack.json"

EXPECTED_TERR_COORDS = {
    "ccar_f_agentes": (0.17, 0.28, "arena_ccar_mcp", "boss_ccar_f"),
    "ccar_f_mcp": (0.50, 0.28, "arena_ccao_fluxos", "boss_ccao_d4"),
    "ccar_f_code": (0.83, 0.28, "arena_ccao_projetos", "boss_ccao_d5"),
    "ccar_f_prompts": (0.30, 0.72, "arena_ccao_prompts", "boss_ccao_d1"),
    "ccar_f_contexto": (0.68, 0.72, "arena_ccao_qualidade", "boss_ccao_d2"),
}

EXPECTED_DOMAIN_COUNTS = {1: 16, 2: 11, 3: 12, 4: 12, 5: 9}
EXPECTED_WEIGHTS = [27, 18, 20, 20, 15]
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}


def validate_and_write_pack() -> None:
    # 1. Validate Official Sections (5 domains summing to 100%)
    assert len(OFFICIAL_SECTIONS) == 5, f"Expected 5 official sections, got {len(OFFICIAL_SECTIONS)}"
    weights = [s["weightPercent"] for s in OFFICIAL_SECTIONS]
    assert weights == EXPECTED_WEIGHTS, f"Unexpected section weights: {weights} (expected {EXPECTED_WEIGHTS})"
    assert sum(weights) == 100, f"Weights sum to {sum(weights)}, expected 100"
    for idx, sec in enumerate(OFFICIAL_SECTIONS, start=1):
        assert sec["sectionNumber"] == idx, f"Bad sectionNumber on section {idx}"
        for k in ("title", "titleEn", "weightLabel", "xpMultiplier", "accentHex", "categoryIds", "summary", "focus"):
            assert sec.get(k), f"Missing '{k}' on section {idx}"

    # 2. Validate Territories (5 islands with exact coords & arenaKey)
    assert len(TERRITORIES) == 5, f"Expected 5 territories, got {len(TERRITORIES)}"
    territories = []
    for idx, t in enumerate(TERRITORIES, start=1):
        tc = dict(t)
        tid = tc["id"]
        assert tid in EXPECTED_TERR_COORDS, f"Unexpected territory id: {tid}"
        exp_mx, exp_my, exp_arena, _ = EXPECTED_TERR_COORDS[tid]
        assert tc["num"] == idx and tc["sectionNumber"] == idx, f"Bad num/sectionNumber on {tid}"
        assert tc["mx"] == exp_mx and tc["my"] == exp_my, f"Bad mx/my on {tid}: {(tc['mx'], tc['my'])}"
        assert tc["arenaKey"] == exp_arena, f"Bad arenaKey on {tid}: {tc.get('arenaKey')}"
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on territory {tid}"
        territories.append(tc)

    terr_ids = {t["id"] for t in territories}

    # 3. Validate Boss Roster (5 bosses with required keys)
    assert len(BOSS_ROSTER) == 5, f"Expected 5 bosses, got {len(BOSS_ROSTER)}"
    boss_keys: set[str] = set()
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in terr_ids, f"Unknown territory {tid} on boss {b.get('bossKey')}"
        _, _, _, exp_boss = EXPECTED_TERR_COORDS[tid]
        assert b["bossKey"] == exp_boss, f"Expected bossKey {exp_boss} for {tid}, got {b['bossKey']}"
        for k in ("bossKey", "terr", "name", "role", "col", "kind", "audioId", "hp", "sig", "relic", "move", "audioTitle"):
            assert b.get(k) is not None and b.get(k) != "", f"Missing '{k}' on boss {b['bossKey']}"
        boss_keys.add(b["bossKey"])

    # 4. Validate Briefings & Lessons (5 territories x 3 lessons = 15 lessons)
    assert set(BRIEFINGS.keys()) == terr_ids, "BRIEFINGS keys must match TERRITORIES ids"
    lesson_audio_ids: set[str] = set()
    lesson_total = 0
    code_lesson_count = 0
    for t in territories:
        tid = t["id"]
        sec_num = t["sectionNumber"]
        br = BRIEFINGS[tid]
        assert br.get("sectionBadge"), f"Missing sectionBadge on briefing {tid}"
        assert br.get("hintAudioId", "").startswith("hint_ccar_f_"), f"Bad hintAudioId on {tid}: {br.get('hintAudioId')}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 3, f"Expected 3 lessons for {tid}, got {len(lessons)}"
        for l_idx, les in enumerate(lessons, start=1):
            expected_aid = f"ccar_f_d{sec_num}_{l_idx}"
            assert les.get("audioId") == expected_aid, f"Expected audioId {expected_aid}, got {les.get('audioId')}"
            lesson_audio_ids.add(expected_aid)
            for k in ("tabLabel", "headline", "script", "realExample", "decisionTable", "glossaryEn", "examTrap", "rule"):
                assert les.get(k), f"Missing '{k}' on lesson {expected_aid}"
            assert len(les["decisionTable"]) >= 3, f"Lesson {expected_aid} needs at least 3 decisionTable rows"
            assert len(les["glossaryEn"]) >= 3, f"Lesson {expected_aid} needs at least 3 glossaryEn items"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Lesson {expected_aid} has codeSnippet without codeLang"
                code_lesson_count += 1
            lesson_total += 1

    assert lesson_total == 15, f"Expected 15 lessons, got {lesson_total}"
    assert code_lesson_count >= 10, f"Expected >= 10 lessons with code snippets, got {code_lesson_count}"
    for b in BOSS_ROSTER:
        assert b["audioId"] in lesson_audio_ids, f"Boss {b['bossKey']} has unknown audioId {b['audioId']}"

    # 5. Validate 60 Original Bilingual EN/PT Scenario Questions
    questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(questions) == 60, f"Expected 60 CCAR-F questions, found {len(questions)}"

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    multi_by_sec: Counter[int] = Counter()
    code_q_count = 0
    correct_letter_dist: Counter[str] = Counter()

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        expected_qid = f"ccar_f_q{idx}"
        assert qid == expected_qid, f"Expected sequential id {expected_qid}, got {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        sec_num = q["sectionNumber"]
        assert tid in terr_ids, f"Unknown territory {tid} on {qid}"
        _, _, _, exp_boss = EXPECTED_TERR_COORDS[tid]
        assert q["bossKey"] == exp_boss, f"{qid}: bossKey {q['bossKey']} != expected {exp_boss} for {tid}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q.get("primary") in VALID_RES_KEYS and q.get("secondary") in VALID_RES_KEYS, f"Invalid res keys on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), f"Missing hint/exp/relic on {qid}"
        assert q.get("enemy") and q["enemy"].get("name") and q["enemy"].get("col"), f"Missing enemy metadata on {qid}"

        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req == 2:
            assert len(opts) == 5, f"Multi-select {qid} should have 5 options, got {len(opts)}"
            assert "Select TWO" in q["prompt"], f"Multi-select {qid} prompt should include 'Select TWO'"
            multi_by_sec[sec_num] += 1
        else:
            assert req == 1 and len(opts) == 4, f"Single-select {qid} should have 4 options, got {len(opts)}"

        for o in opts:
            assert o.get("id") and o.get("t") and o.get("tPt"), f"{qid} opt {o.get('id')} missing id/EN/PT"
            if o.get("ok"):
                correct_letter_dist[o["id"]] += 1
            else:
                assert o.get("why"), f"{qid} wrong opt {o.get('id')} missing Portuguese 'why'"

        sec_counts[sec_num] += 1

    assert dict(sorted(sec_counts.items())) == EXPECTED_DOMAIN_COUNTS, (
        f"Domain question distribution mismatch: got {dict(sorted(sec_counts.items()))}, "
        f"expected {EXPECTED_DOMAIN_COUNTS}"
    )
    assert sum(multi_by_sec.values()) == 5, f"Expected 5 multi-select questions, got {sum(multi_by_sec.values())}"
    assert all(multi_by_sec[s] == 1 for s in range(1, 6)), (
        f"Expected 1 multi-select per domain, got {dict(sorted(multi_by_sec.items()))}"
    )
    assert code_q_count >= 14, f"Expected >= 14 questions with codeSnippet, got {code_q_count}"

    # 6. Build Simulado Config & Complete Pack Payload
    quotas = [
        {"sec": 1, "n": 16},
        {"sec": 2, "n": 11},
        {"sec": 3, "n": 12},
        {"sec": 4, "n": 12},
        {"sec": 5, "n": 9},
    ]
    assert sum(item["n"] for item in quotas) == 60, "Simulado quotas must sum to 60"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Domain {item['sec']} has fewer questions than quota!"

    pack = {
        "packId": "ccar-f-en-pt",
        "certId": "ccar_f",
        "certCode": "CCAR-F",
        "certName": "Claude Certified Architect – Foundations",
        "shortName": "IMPÉRIO CCAR-F · CLAUDE ARCHITECT",
        "provider": "anthropic",
        "providerLabel": "Anthropic",
        "accentHex": "#E06C43",
        "mapArtKey": "archipelago_ccar_f",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código SDK/MCP/CI",
        "examVersion": "1.2 (Dez/2026)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Anthropic Claude Certified Architect – Foundations (CCAR-F) Official Exam Guide v1.2 (Effective December 2026 · 5 Domains · 60 Items · 120 Min · US$ 125)",
        "passingScore1000": 720,
        "simuladoConfig": {
            "total": 60,
            "durationMin": 120,
            "weightsLabel": "27/18/20/20/15%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Orquestração Agêntica", "minRatio": 0, "badge": "Cidadela do Agent SDK"},
            {"id": 2, "name": "Era II · Forja MCP & Claude Code", "minRatio": 0.25, "badge": "Protocolo & Rules"},
            {"id": 3, "name": "Era III · Templo do JSON & Batch", "minRatio": 0.55, "badge": "Saída Estruturada"},
            {"id": 4, "name": "Era IV · Mestre Arquiteto CCAR-F", "minRatio": 0.80, "badge": "Maravilha Anthropic"},
        ],
        "resMeta": [
            {"key": "ethics", "icon": "🛡️", "name": "Guardrails & Hooks", "col": "#14b8a6"},
            {"key": "finops", "icon": "💰", "name": "Eficiência & Batch", "col": "#f59e0b"},
            {"key": "velocity", "icon": "⚡", "name": "Orquestração & CI", "col": "#fb923c"},
            {"key": "accuracy", "icon": "🎯", "name": "Precisão & Schema", "col": "#e06c43"},
        ],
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
        f"  Pack: {pack['packId']} | Cert: {pack['certCode']} ({pack['examVersion']}) | Passing: {pack['passingScore1000']}/1000\n"
        f"  Questions: {len(questions)} ({sum(multi_by_sec.values())} multi-select [1/domain], {code_q_count} with code snippets)\n"
        f"  By Domain: {dict(sorted(sec_counts.items()))} (Simulado quotas: {[q['n'] for q in quotas]})\n"
        f"  Correct option letters: {dict(sorted(correct_letter_dist.items()))}\n"
        f"  Lessons: {lesson_total} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Weights sum: {sum(weights)}%"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
