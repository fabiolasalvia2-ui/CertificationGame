#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile, strictly validate, and package content/packs/ace-pack.json
for the Google Cloud Associate Cloud Engineer (ACE · 2026 4-Section Exam Guide).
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

OUT_PACK = ROOT / "content" / "packs" / "ace-pack.json"

EXPECTED_MINIMAP_COORDS = {
    "ace_setup":       (0.27, 0.27),
    "ace_plan_deploy": (0.74, 0.27),
    "ace_operations":  (0.27, 0.73),
    "ace_security":    (0.73, 0.73),
}

EXPECTED_ARENA_KEYS = {
    "ace_setup":       "arena_ace_ops",
    "ace_plan_deploy": "arena_pca_citadel",
    "ace_operations":  "arena_pmle_serving",
    "ace_security":    "arena_pcse_fortress",
}

EXPECTED_BOSS_KEYS = {
    "ace_setup":       "boss_ace",
    "ace_plan_deploy": "boss_pca",
    "ace_operations":  "boss_pmle_d4",
    "ace_security":    "boss_pcse",
}

EXPECTED_SECTION_COUNTS = {1: 12, 2: 18, 3: 18, 4: 12}
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"arrows", "lightning", "trebuchet", "monk"}
VALID_SIGS = {"horn", "lightning", "shield", "anvil", "monk"}


def validate_and_write_pack() -> None:
    # 1. Validate Official Sections (4 sections, 20/30/30/20% = 100%)
    assert len(OFFICIAL_SECTIONS) == 4, f"Expected 4 sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    assert [s["weightPercent"] for s in OFFICIAL_SECTIONS] == [20, 30, 30, 20], (
        "Expected exact ACE 2026 section weights [20, 30, 30, 20]"
    )
    for sec in OFFICIAL_SECTIONS:
        assert sec.get("categoryIds"), f"Missing categoryIds on section {sec['sectionNumber']}"
        assert sec.get("accentHex") and sec.get("summary"), (
            f"Missing accentHex/summary on section {sec['sectionNumber']}"
        )
        assert isinstance(sec.get("xpMultiplier"), (int, float)), (
            f"Missing xpMultiplier on section {sec['sectionNumber']}"
        )

    # 2. Validate Territories (4 islands, exact 2x2 grid coords + arenaKey)
    assert len(TERRITORIES) == 4, f"Expected 4 territories, found {len(TERRITORIES)}"
    territories = []
    terr_by_id = {}
    for t in TERRITORIES:
        tc = dict(t)
        tid = tc["id"]
        exp_mx, exp_my = EXPECTED_MINIMAP_COORDS[tid]
        assert (tc["mx"], tc["my"]) == (exp_mx, exp_my), (
            f"Territory {tid} coords {(tc['mx'], tc['my'])} != {(exp_mx, exp_my)}"
        )
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), (
                f"Missing numeric {coord_k} on territory {tid}"
            )
        assert tc.get("arenaKey") == EXPECTED_ARENA_KEYS[tid], (
            f"Territory {tid} arenaKey {tc.get('arenaKey')} != {EXPECTED_ARENA_KEYS[tid]}"
        )
        territories.append(tc)
        terr_by_id[tid] = tc

    terr_ids = set(terr_by_id.keys())

    # 3. Validate Boss Roster (4 entries matching territory bossKeys)
    assert len(BOSS_ROSTER) == 4, f"Expected 4 bosses, found {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    for b in BOSS_ROSTER:
        assert b["terr"] in terr_ids, f"Unknown territory {b['terr']} in BOSS_ROSTER"
        assert b["bossKey"] == EXPECTED_BOSS_KEYS[b["terr"]], (
            f"Boss key {b['bossKey']} != {EXPECTED_BOSS_KEYS[b['terr']]} for {b['terr']}"
        )
        assert b.get("sig") in VALID_SIGS, f"Invalid sig {b.get('sig')} on boss {b['bossKey']}"
        boss_by_terr[b["terr"]] = b["bossKey"]

    # 4. Validate Briefings & 12 Lessons (3 per territory, ace_d1_1..ace_d4_3, hint_ace_*)
    assert set(BRIEFINGS.keys()) == terr_ids, "BRIEFINGS keys must match TERRITORIES ids"
    lesson_audio_ids: set[str] = set()
    lesson_audio_by_terr: dict[str, set[str]] = {}
    lesson_title_by_aid: dict[str, str] = {}
    code_lesson_count = 0
    lesson_total = 0

    for t in territories:
        tid = t["id"]
        sec_num = t["sectionNumber"]
        br = BRIEFINGS[tid]
        assert br.get("sectionBadge"), f"Missing sectionBadge on briefing {tid}"
        hint_id = br.get("hintAudioId", "")
        assert hint_id.startswith("hint_ace_"), f"Invalid hintAudioId {hint_id} on {tid}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 3, f"Expected 3 lessons on {tid}, found {len(lessons)}"
        lesson_audio_by_terr[tid] = set()
        for idx, les in enumerate(lessons, start=1):
            expected_aid = f"ace_d{sec_num}_{idx}"
            assert les.get("audioId") == expected_aid, (
                f"Expected audioId {expected_aid} on {tid} lesson {idx}, got {les.get('audioId')}"
            )
            for req_field in (
                "tabLabel",
                "headline",
                "script",
                "realExample",
                "decisionTable",
                "glossaryEn",
                "examTrap",
                "rule",
            ):
                assert les.get(req_field), f"Missing {req_field} on lesson {expected_aid}"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Missing codeLang on lesson {expected_aid}"
                code_lesson_count += 1
            lesson_audio_ids.add(expected_aid)
            lesson_audio_by_terr[tid].add(expected_aid)
            lesson_title_by_aid[expected_aid] = les["tabLabel"]
            lesson_total += 1

    assert lesson_total == 12, f"Expected 12 official lessons, found {lesson_total}"
    assert code_lesson_count >= 8, f"Expected >= 8 lessons with code snippets, found {code_lesson_count}"

    # 5. Validate & deterministically balance answer positions across all 60 questions
    raw_questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(raw_questions) == 60, f"Expected 60 ACE questions, found {len(raw_questions)}"

    questions = []
    single_slot_cycle = [
        0, 2, 1, 3, 2, 0, 3, 1, 1, 3, 0, 2, 3, 1,
        2, 0, 1, 3, 0, 2, 3, 1, 2, 0, 3, 1, 0, 2,
        1, 3, 2, 0, 3, 0, 1, 2, 0, 3, 2, 1, 2, 0,
        3, 1, 0, 2, 1, 3, 2, 1, 0, 3, 1, 2, 3, 0,
    ]
    assert Counter(single_slot_cycle) == {0: 14, 1: 14, 2: 14, 3: 14}
    single_idx = 0

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    opt_letter_counts: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q_raw in enumerate(raw_questions, start=1):
        q = dict(q_raw)
        qid = q["id"]
        expected_qid = f"ace_q{idx}"
        assert qid == expected_qid, f"Expected sequential id {expected_qid}, got {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        terr_id = q["terr"]
        assert terr_id in terr_ids, f"Unknown territory {terr_id} on {qid}"
        assert q["sectionNumber"] == terr_by_id[terr_id]["sectionNumber"], (
            f"sectionNumber mismatch on {qid}"
        )
        assert q["bossKey"] == boss_by_terr[terr_id], (
            f"bossKey {q['bossKey']} != {boss_by_terr[terr_id]} on {qid}"
        )
        assert q["audioId"] in lesson_audio_by_terr[terr_id], (
            f"audioId {q['audioId']} does not belong to territory {terr_id} on {qid}"
        )
        assert q.get("audioTitle") == lesson_title_by_aid[q["audioId"]], (
            f"audioTitle {q.get('audioTitle')} != {lesson_title_by_aid[q['audioId']]} on {qid}"
        )
        assert q.get("primary") in VALID_RES_KEYS, f"Invalid primary on {qid}"
        assert q.get("secondary") in VALID_RES_KEYS, f"Invalid secondary on {qid}"
        assert q.get("weapon") in VALID_WEAPONS, f"Invalid weapon on {qid}"
        assert q.get("sig") in VALID_SIGS, f"Invalid sig on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), (
            f"Missing hint/exp/relic/relicTitle on {qid}"
        )
        assert q.get("tags"), f"Missing tags on {qid}"

        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = [dict(o) for o in q.get("opts", [])]
        assert len(opts) >= (5 if req == 2 else 4), f"Too few options on {qid}"
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"

        if req == 1 and len(opts) == 4:
            target_pos = single_slot_cycle[single_idx]
            single_idx += 1
            cur_pos = next(i for i, o in enumerate(opts) if o.get("ok"))
            if cur_pos != target_pos:
                opts[cur_pos], opts[target_pos] = opts[target_pos], opts[cur_pos]
            for j, letter in enumerate(("a", "b", "c", "d")):
                opts[j]["id"] = letter
            q["opts"] = opts
            opt_letter_counts[opts[target_pos]["id"]] += 1
        else:
            q["opts"] = opts
            if req > 1:
                multi_count += 1

        seen_opt_ids = set()
        for o in q["opts"]:
            oid = o.get("id")
            assert oid and oid not in seen_opt_ids, f"Invalid/duplicate opt id {oid} on {qid}"
            seen_opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if not o.get("ok"):
                assert o.get("why"), f"{qid} wrong opt {oid} missing Portuguese 'why'"

        sec_counts[q["sectionNumber"]] += 1
        questions.append(q)

    assert dict(sorted(sec_counts.items())) == EXPECTED_SECTION_COUNTS, (
        f"Expected section counts {EXPECTED_SECTION_COUNTS}, got {dict(sorted(sec_counts.items()))}"
    )
    assert multi_count == 4, f"Expected exactly 4 multi-select questions, found {multi_count}"
    assert code_q_count >= 16, f"Expected >= 16 code snippet questions, found {code_q_count}"
    assert dict(sorted(opt_letter_counts.items())) == {"a": 14, "b": 14, "c": 14, "d": 14}, (
        f"Expected balanced answer distribution, got {dict(sorted(opt_letter_counts.items()))}"
    )

    # 6. Validate Simulado Config (50 Qs, 120 min, 20/30/30/20% -> [10, 15, 15, 10])
    quotas = [
        {"sec": 1, "n": 10},
        {"sec": 2, "n": 15},
        {"sec": 3, "n": 15},
        {"sec": 4, "n": 10},
    ]
    assert sum(item["n"] for item in quotas) == 50, "Simulado quotas must sum to 50"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], (
            f"Section {item['sec']} has fewer questions ({sec_counts[item['sec']]}) than quota ({item['n']})"
        )

    res_meta = [
        {"key": "ethics", "icon": "🛡️", "name": "IAM & Segurança", "col": "#14b8a6"},
        {"key": "finops", "icon": "💰", "name": "Billing & FinOps", "col": "#f59e0b"},
        {"key": "velocity", "icon": "⚡", "name": "CLI & Automação", "col": "#38bdf8"},
        {"key": "accuracy", "icon": "🎯", "name": "Ops & Arquitetura", "col": "#10b981"},
    ]
    assert {r["key"] for r in res_meta} == VALID_RES_KEYS, "resMeta keys mismatch"

    pack = {
        "packId": "ace-en-pt",
        "certId": "ace",
        "certCode": "ACE",
        "certName": "Associate Cloud Engineer",
        "shortName": "IMPÉRIO ACE · CLOUD ENGINEER",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#10B981",
        "mapArtKey": "archipelago_gcp_4",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 CLI gcloud/kubectl/Terraform",
        "examVersion": "2026 (4 Seções)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Associate Cloud Engineer (ACE) Official 4-Section Exam Guide (2026 · 20/30/30/20% · 50–60 Qs · 120 min · US$ 125)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 50,
            "durationMin": 120,
            "weightsLabel": "20/30/30/20%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Fundação & gcloud CLI", "minRatio": 0, "badge": "Forte da Hierarquia"},
            {"id": 2, "name": "Era II · Compute, Dados & VPC", "minRatio": 0.25, "badge": "Cidadela Terraform & GKE"},
            {"id": 3, "name": "Era III · SRE & Observabilidade", "minRatio": 0.55, "badge": "Torre Ops Agent & kubectl"},
            {"id": 4, "name": "Era IV · Mestre ACE Google Cloud", "minRatio": 0.80, "badge": "Fortaleza Menor Privilégio"},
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
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with CLI/Terraform/SQL/JSON snippets)\n"
        f"  By Section: {dict(sorted(sec_counts.items()))}\n"
        f"  Single-Select Answer Distribution: {dict(sorted(opt_letter_counts.items()))}\n"
        f"  Lessons: {lesson_total} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Simulado: 50 Qs (10/15/15/10)"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
