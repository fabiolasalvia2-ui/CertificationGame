#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile, strictly validate, and package content/packs/ccar_p-pack.json
for Anthropic Claude Certified Architect – Professional (CCAR-P, Official Exam Guide 2026).

Does NOT modify any files outside scripts/ccar_p_data/ and content/packs/ccar_p-pack.json.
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

OUT_PACK = ROOT / "content" / "packs" / "ccar_p-pack.json"

EXPECTED_TERRITORIES = {
    "ccar_p_design":       {"num": 1, "sec": 1, "weight": 17, "col": "#C2410C", "mx": 0.14, "my": 0.27, "arenaKey": "arena_ccar_mcp",        "bossKey": "boss_ccar_p",  "qCount": 10},
    "ccar_p_modelos":      {"num": 2, "sec": 2, "weight": 13, "col": "#F59E0B", "mx": 0.38, "my": 0.27, "arenaKey": "arena_ccao_modelos",    "bossKey": "boss_ccao_d3", "qCount": 8},
    "ccar_p_integracao":   {"num": 3, "sec": 3, "weight": 19, "col": "#EA580C", "mx": 0.63, "my": 0.28, "arenaKey": "arena_ccao_fluxos",     "bossKey": "boss_ccao_d4", "qCount": 11},
    "ccar_p_evals":        {"num": 4, "sec": 4, "weight": 16, "col": "#10B981", "mx": 0.87, "my": 0.27, "arenaKey": "arena_ccao_qualidade",  "bossKey": "boss_ccao_d2", "qCount": 10},
    "ccar_p_governanca":   {"num": 5, "sec": 5, "weight": 14, "col": "#14B8A6", "mx": 0.25, "my": 0.72, "arenaKey": "arena_ccao_governanca", "bossKey": "boss_ccao_d6", "qCount": 8},
    "ccar_p_stakeholders": {"num": 6, "sec": 6, "weight": 14, "col": "#A855F7", "mx": 0.53, "my": 0.72, "arenaKey": "arena_ccao_projetos",   "bossKey": "boss_ccao_d5", "qCount": 8},
    "ccar_p_devprod":      {"num": 7, "sec": 7, "weight": 7,  "col": "#FB7185", "mx": 0.80, "my": 0.72, "arenaKey": "arena_ccdv_api",        "bossKey": "boss_ccao_d1", "qCount": 5},
}

VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"arrows", "trebuchet", "lightning", "monk"}
VALID_SIGS = {"monk", "lightning", "horn", "shield", "anvil"}


def balance_question_options(raw_questions: list[dict]) -> list[dict]:
    """Deterministically balance correct option positions across a/b/c/d (and a..e for multi-select)
    so the UI—which renders options in pack order—has an unbiased answer key distribution."""
    rng = random.Random(20261223)
    single_targets = ([0, 1, 2, 3] * 14)[:55]
    rng.shuffle(single_targets)
    single_idx = 0

    multi_pairs = [(0, 2), (1, 3), (2, 4), (0, 4), (1, 3)]
    multi_idx = 0

    letters = ["a", "b", "c", "d", "e"]
    balanced: list[dict] = []

    for q in raw_questions:
        qc = dict(q)
        opts = [dict(o) for o in q["opts"]]
        ok_opts = [o for o in opts if o.get("ok")]
        bad_opts = [o for o in opts if not o.get("ok")]
        rng.shuffle(bad_opts)

        if len(ok_opts) == 1 and len(opts) == 4:
            target = single_targets[single_idx]
            single_idx += 1
            placed: list[dict | None] = [None] * 4
            placed[target] = ok_opts[0]
            bi = 0
            for pos in range(4):
                if placed[pos] is None:
                    placed[pos] = bad_opts[bi]
                    bi += 1
            reordered = [p for p in placed if p is not None]
        elif len(ok_opts) == 2 and len(opts) == 5:
            p0, p1 = multi_pairs[multi_idx % len(multi_pairs)]
            multi_idx += 1
            placed5: list[dict | None] = [None] * 5
            placed5[p0] = ok_opts[0]
            placed5[p1] = ok_opts[1]
            bi = 0
            for pos in range(5):
                if placed5[pos] is None:
                    placed5[pos] = bad_opts[bi]
                    bi += 1
            reordered = [p for p in placed5 if p is not None]
        else:
            reordered = opts

        for pos, opt in enumerate(reordered):
            opt["id"] = letters[pos]
        qc["opts"] = reordered
        balanced.append(qc)

    return balanced


def validate_and_write_pack() -> None:
    # 1. Validate 7 official sections
    assert len(OFFICIAL_SECTIONS) == 7, f"Expected 7 official sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"

    sec_by_num = {}
    for sec in OFFICIAL_SECTIONS:
        snum = sec["sectionNumber"]
        sec_by_num[snum] = sec
        assert sec.get("title") and sec.get("titleEn"), f"Missing title/titleEn on section {snum}"
        assert sec.get("categoryIds") and len(sec["categoryIds"]) == 1, f"Invalid categoryIds on section {snum}"
        assert sec.get("accentHex") and sec.get("summary") and sec.get("xpMultiplier"), (
            f"Missing accentHex/summary/xpMultiplier on section {snum}"
        )
        tid = sec["categoryIds"][0]
        exp = EXPECTED_TERRITORIES[tid]
        assert sec["weightPercent"] == exp["weight"], (
            f"Section {snum} ({tid}) weight={sec['weightPercent']}, expected {exp['weight']}"
        )
        assert sec["accentHex"].upper() == exp["col"].upper(), (
            f"Section {snum} accentHex={sec['accentHex']}, expected {exp['col']}"
        )

    # 2. Validate 7 territories & exact coordinates / arenaKey
    assert len(TERRITORIES) == 7, f"Expected 7 territories, found {len(TERRITORIES)}"
    territories = []
    for t in TERRITORIES:
        tc = dict(t)
        tid = tc["id"]
        assert tid in EXPECTED_TERRITORIES, f"Unexpected territory id: {tid}"
        exp = EXPECTED_TERRITORIES[tid]
        assert tc["num"] == exp["num"], f"{tid}: num={tc['num']}, expected {exp['num']}"
        assert tc["sectionNumber"] == exp["sec"], f"{tid}: sectionNumber={tc['sectionNumber']}, expected {exp['sec']}"
        assert tc["col"].upper() == exp["col"].upper(), f"{tid}: col={tc['col']}, expected {exp['col']}"
        assert tc["mx"] == exp["mx"] and tc["my"] == exp["my"], (
            f"{tid}: (mx,my)=({tc['mx']},{tc['my']}), expected ({exp['mx']},{exp['my']})"
        )
        assert tc["cx"] == 0.18 and tc["cy"] == 0.56 and tc["ex"] == 0.79 and tc["ey"] == 0.56, (
            f"{tid}: unexpected battle coords cx={tc.get('cx')} cy={tc.get('cy')} ex={tc.get('ex')} ey={tc.get('ey')}"
        )
        assert tc.get("arenaKey") == exp["arenaKey"], (
            f"{tid}: arenaKey={tc.get('arenaKey')}, expected {exp['arenaKey']}"
        )
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on {tid}"
        territories.append(tc)

    terr_ids = {t["id"] for t in territories}
    assert terr_ids == set(EXPECTED_TERRITORIES.keys()), "Territory IDs mismatch"

    # 3. Validate 7 bosses
    assert len(BOSS_ROSTER) == 7, f"Expected 7 bosses, found {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in EXPECTED_TERRITORIES, f"Unknown boss territory: {tid}"
        exp = EXPECTED_TERRITORIES[tid]
        assert b["bossKey"] == exp["bossKey"], f"Boss for {tid} has bossKey={b['bossKey']}, expected {exp['bossKey']}"
        assert b.get("name") and b.get("role") and b.get("relic") and b.get("move"), f"Incomplete boss entry for {tid}"
        assert b.get("sig") in VALID_SIGS, f"Invalid boss sig {b.get('sig')} on {tid}"
        boss_by_terr[tid] = b
    boss_keys = {b["bossKey"] for b in BOSS_ROSTER}

    # 4. Validate 14 briefings/lessons (2 per territory, exact audioIds ccar_p_d1_1..ccar_p_d7_2)
    assert set(BRIEFINGS.keys()) == terr_ids, "BRIEFINGS keys must match TERRITORIES ids"
    lesson_audio_ids: set[str] = set()
    code_lesson_count = 0
    for t in territories:
        tid = t["id"]
        num = t["num"]
        br = BRIEFINGS[tid]
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        assert br.get("hintAudioId", "").startswith("hint_ccar_p_"), (
            f"Invalid hintAudioId on {tid}: {br.get('hintAudioId')}"
        )
        lessons = br.get("lessons", [])
        assert len(lessons) == 2, f"Expected 2 lessons for {tid}, found {len(lessons)}"
        for idx, les in enumerate(lessons, start=1):
            expected_aid = f"ccar_p_d{num}_{idx}"
            assert les.get("audioId") == expected_aid, (
                f"{tid} lesson {idx}: audioId={les.get('audioId')}, expected {expected_aid}"
            )
            lesson_audio_ids.add(expected_aid)
            for req_field in ("tabLabel", "headline", "script", "realExample", "decisionTable", "glossaryEn", "examTrap", "rule"):
                assert les.get(req_field), f"Missing {req_field} on lesson {expected_aid}"
            assert len(les["decisionTable"]) >= 3, f"Lesson {expected_aid} needs >= 3 decisionTable rows"
            assert len(les["glossaryEn"]) >= 3, f"Lesson {expected_aid} needs >= 3 glossaryEn items"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Missing codeLang for codeSnippet on lesson {expected_aid}"
                code_lesson_count += 1

    assert len(lesson_audio_ids) == 14, f"Expected 14 lessons, found {len(lesson_audio_ids)}"
    for b in BOSS_ROSTER:
        assert b["audioId"] in lesson_audio_ids, f"Boss {b['bossKey']} has unknown audioId {b['audioId']}"

    # 5. Validate all 60 questions (after deterministic option-position balancing)
    questions = balance_question_options([*QUESTIONS_PART1, *QUESTIONS_PART2])
    assert len(questions) == 60, f"Expected 60 CCAR-P questions, found {len(questions)}"

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    terr_counts: Counter[str] = Counter()
    audio_counts: Counter[str] = Counter()
    ok_letter_counts: Counter[str] = Counter()
    single_ok_counts: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q in enumerate(questions, start=1):
        expected_qid = f"ccar_p_q{idx}"
        qid = q["id"]
        assert qid == expected_qid, f"Expected sequential id {expected_qid}, found {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        assert tid in terr_ids, f"Unknown territory {tid} on {qid}"
        exp = EXPECTED_TERRITORIES[tid]
        assert q["sectionNumber"] == exp["sec"], f"{qid}: sectionNumber={q['sectionNumber']}, expected {exp['sec']}"
        assert q["bossKey"] == exp["bossKey"], f"{qid}: bossKey={q['bossKey']}, expected {exp['bossKey']}"
        assert q["bossKey"] in boss_keys, f"Unknown bossKey {q['bossKey']} on {qid}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q["audioId"].startswith(f"ccar_p_d{exp['sec']}_"), (
            f"{qid}: audioId {q['audioId']} does not belong to domain {exp['sec']}"
        )
        assert q.get("primary") in VALID_RES_KEYS and q.get("secondary") in VALID_RES_KEYS, (
            f"{qid}: invalid primary/secondary resource keys ({q.get('primary')}, {q.get('secondary')})"
        )
        assert q.get("weapon") in VALID_WEAPONS, f"{qid}: invalid weapon {q.get('weapon')}"
        assert q.get("sig") in VALID_SIGS, f"{qid}: invalid sig {q.get('sig')}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), (
            f"Missing hint/exp/relic/relicTitle on {qid}"
        )

        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        assert len(opts) >= (5 if req > 1 else 4), f"{qid}: too few options ({len(opts)}) for requiredSelections={req}"
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
            assert "Select TWO" in q["prompt"], f"{qid}: multi-select English prompt should include 'Select TWO'"
            assert "Selecione DOIS" in q["promptPt"], f"{qid}: multi-select PT prompt should include 'Selecione DOIS'"

        opt_ids = set()
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in opt_ids, f"{qid}: invalid/duplicate opt id {oid}"
            opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if o.get("ok"):
                ok_letter_counts[oid] += 1
                if req == 1:
                    single_ok_counts[oid] += 1
            else:
                assert o.get("why") and len(o["why"].strip()) >= 15, (
                    f"{qid} wrong opt {oid} missing substantive Portuguese 'why'"
                )

        sec_counts[q["sectionNumber"]] += 1
        terr_counts[tid] += 1
        audio_counts[q["audioId"]] += 1

    # Verify balanced single-select correct option distribution across a/b/c/d
    for letter in ("a", "b", "c", "d"):
        assert 12 <= single_ok_counts[letter] <= 15, (
            f"Unbalanced single-select answer key for '{letter}': {dict(single_ok_counts)}"
        )

    # Verify proportional domain question counts (10, 8, 11, 10, 8, 8, 5)
    for tid, exp in EXPECTED_TERRITORIES.items():
        assert terr_counts[tid] == exp["qCount"], (
            f"Territory {tid} has {terr_counts[tid]} questions, expected {exp['qCount']}"
        )
    # Verify every lesson has at least 2 questions mapped to it
    for aid in sorted(lesson_audio_ids):
        assert audio_counts[aid] >= 2, f"Lesson {aid} only has {audio_counts[aid]} questions mapped"
    # Verify multi-select & code snippet requirements
    assert multi_count == 5, f"Expected 5 multi-select questions, found {multi_count}"
    assert code_q_count >= 10, f"Expected >= 10 code-snippet questions, found {code_q_count}"

    # Verify anchorQId on BOSS_ROSTER exists
    for b in BOSS_ROSTER:
        assert b["anchorQId"] in seen_ids, f"Boss {b['bossKey']} has unknown anchorQId {b['anchorQId']}"

    quotas = [
        {"sec": 1, "n": 10},
        {"sec": 2, "n": 8},
        {"sec": 3, "n": 11},
        {"sec": 4, "n": 10},
        {"sec": 5, "n": 8},
        {"sec": 6, "n": 8},
        {"sec": 7, "n": 5},
    ]
    assert sum(q["n"] for q in quotas) == 60, "Simulado quotas must sum to 60"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Section {item['sec']} has fewer questions than quota!"

    res_meta = [
        {"key": "ethics",   "icon": "🛡️", "name": "Governança & Risco",  "col": "#14b8a6"},
        {"key": "finops",   "icon": "💰", "name": "FinOps & Tokens",      "col": "#f59e0b"},
        {"key": "velocity", "icon": "⚡", "name": "Integração & Escala",  "col": "#ea580c"},
        {"key": "accuracy", "icon": "🎯", "name": "Evals & Arquitetura",  "col": "#10b981"},
    ]
    assert {r["key"] for r in res_meta} == VALID_RES_KEYS, "resMeta keys must match engine keys"

    pack = {
        "packId": "ccar-p-en-pt",
        "certId": "ccar_p",
        "certCode": "CCAR-P",
        "certName": "Claude Certified Architect – Professional",
        "shortName": "IMPÉRIO CLAUDE · CCAR-P",
        "provider": "anthropic",
        "providerLabel": "Anthropic",
        "accentHex": "#C2410C",
        "mapArtKey": "archipelago_ccar_p",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 JSON/Python/YAML",
        "examVersion": "2026 (Guia Oficial)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Anthropic Claude Certified Architect – Professional (CCAR-P) Official Exam Guide 2026 · 7 Domains · 60 Scored Items (63–70 Total) · 120 min · 720/1000 · US$ 175 · Valid 12 Months",
        "passingScore1000": 720,
        "simuladoConfig": {
            "total": 60,
            "durationMin": 120,
            "weightsLabel": "17/13/19/16/14/14/7%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Forja de Arquitetura",    "minRatio": 0,    "badge": "Cidadela de Sistemas"},
            {"id": 2, "name": "Era II · Malha MCP & RAG",        "minRatio": 0.22, "badge": "Ponte Enterprise"},
            {"id": 3, "name": "Era III · Tribunal de Evals",     "minRatio": 0.50, "badge": "Fortaleza de Governança"},
            {"id": 4, "name": "Era IV · Arquiteto Mestre CCAR-P","minRatio": 0.78, "badge": "Maravilha Anthropic"},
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

    # Verify JSON round-trip parseability
    parsed = json.loads(OUT_PACK.read_text(encoding="utf-8"))
    assert len(parsed["questions"]) == 60
    assert len(parsed["territories"]) == 7
    assert len(parsed["officialExamSections"]) == 7
    assert len(parsed["bossRoster"]) == 7

    print(
        f"SUCCESS! Validated & wrote {OUT_PACK.relative_to(ROOT)} ({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with JSON/Python/YAML/MD code)\n"
        f"  By Domain: {dict(sorted(sec_counts.items()))} (Quotas: {[q['n'] for q in quotas]})\n"
        f"  Lessons: {len(lesson_audio_ids)} ({code_lesson_count} with code snippets)\n"
        f"  Lesson Coverage: {dict(sorted(audio_counts.items()))}\n"
        f"  Correct Option IDs: {dict(sorted(ok_letter_counts.items()))}\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Weights Sum: {weight_sum}%"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
