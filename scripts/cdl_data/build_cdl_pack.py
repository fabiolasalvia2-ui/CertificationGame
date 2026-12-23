#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile, strictly validate, and package content/packs/cdl-pack.json
for Google Cloud Digital Leader (CDL — 2026 Official 6-Domain Exam Guide).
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

OUT_PACK = ROOT / "content" / "packs" / "cdl-pack.json"

EXPECTED_TERRITORIES = {
    "cdl_transformacao": (1, 17, "#38BDF8", 0.18, 0.28, "arena_cdl_agora", "boss_cdl"),
    "cdl_dados":         (2, 16, "#06B6D4", 0.50, 0.28, "arena_pde_stream", "boss_pde"),
    "cdl_ia":            (3, 16, "#A855F7", 0.82, 0.26, "arena_modelos", "boss_q3"),
    "cdl_modernizacao":  (4, 17, "#10B981", 0.18, 0.72, "arena_ace_ops", "boss_ace"),
    "cdl_seguranca":     (5, 17, "#14B8A6", 0.50, 0.72, "arena_pcse_fortress", "boss_pcse"),
    "cdl_operacoes":     (6, 17, "#F59E0B", 0.81, 0.68, "arena_cloud_mlops", "boss_q78"),
}

VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"arrows", "lightning", "monk", "trebuchet"}


def validate_and_write_pack() -> None:
    # 1. Validate Official Sections (6 domains summing to 100%)
    assert len(OFFICIAL_SECTIONS) == 6, f"Expected 6 official sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    sec_by_num = {}
    for sec in OFFICIAL_SECTIONS:
        snum = sec["sectionNumber"]
        assert snum not in sec_by_num, f"Duplicate sectionNumber {snum}"
        sec_by_num[snum] = sec
        assert sec.get("categoryIds") and len(sec["categoryIds"]) == 1, f"Missing categoryIds on section {snum}"
        assert sec.get("accentHex") and sec.get("summary") and sec.get("focus"), f"Missing metadata on section {snum}"
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing numeric xpMultiplier on section {snum}"
        tid = sec["categoryIds"][0]
        exp_num, exp_w, exp_col, *_ = EXPECTED_TERRITORIES[tid]
        assert snum == exp_num, f"Section {snum} mismatched expected {exp_num} for {tid}"
        assert sec["weightPercent"] == exp_w, f"Section {snum} weight {sec['weightPercent']} != {exp_w}"
        assert sec["accentHex"].upper() == exp_col.upper(), f"Section {snum} accentHex mismatch"

    # 2. Validate Territories (6 islands, exact coords & arenaKey)
    assert len(TERRITORIES) == 6, f"Expected 6 territories, found {len(TERRITORIES)}"
    territories = []
    terr_by_id = {}
    for t in TERRITORIES:
        tc = dict(t)
        tid = tc["id"]
        assert tid in EXPECTED_TERRITORIES, f"Unexpected territory id {tid}"
        exp_num, _, exp_col, exp_mx, exp_my, exp_arena, _ = EXPECTED_TERRITORIES[tid]
        assert tc["num"] == exp_num and tc["sectionNumber"] == exp_num, f"Num/sec mismatch on {tid}"
        assert tc["col"].upper() == exp_col.upper(), f"Color mismatch on {tid}"
        assert tc["mx"] == exp_mx and tc["my"] == exp_my, f"Minimap coords mismatch on {tid}"
        assert tc["cx"] == 0.18 and tc["cy"] == 0.56 and tc["ex"] == 0.79 and tc["ey"] == 0.56, f"Battle coords mismatch on {tid}"
        assert tc.get("arenaKey") == exp_arena, f"arenaKey mismatch on {tid}: {tc.get('arenaKey')} != {exp_arena}"
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on {tid}"
        territories.append(tc)
        terr_by_id[tid] = tc

    # 3. Validate Boss Roster (6 entries matching exact bossKeys)
    assert len(BOSS_ROSTER) == 6, f"Expected 6 bosses, found {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    boss_keys = set()
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in terr_by_id, f"Boss references unknown territory {tid}"
        exp_boss = EXPECTED_TERRITORIES[tid][6]
        assert b["bossKey"] == exp_boss, f"Boss key mismatch for {tid}: {b['bossKey']} != {exp_boss}"
        assert b["bossKey"] not in boss_keys, f"Duplicate bossKey {b['bossKey']}"
        boss_keys.add(b["bossKey"])
        boss_by_terr[tid] = b["bossKey"]

    # 4. Validate Briefings & 12 Official Lessons (cdl_d1_1..cdl_d6_2)
    assert set(BRIEFINGS.keys()) == set(terr_by_id.keys()), "BRIEFINGS keys must match TERRITORIES ids"
    lesson_audio_ids: set[str] = set()
    lesson_tab_by_id: dict[str, str] = {}
    lesson_total = 0
    for tid, br in BRIEFINGS.items():
        snum = terr_by_id[tid]["sectionNumber"]
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        assert str(br.get("hintAudioId", "")).startswith("hint_cdl_"), f"Invalid hintAudioId on {tid}: {br.get('hintAudioId')}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 2, f"Expected 2 lessons on {tid}, found {len(lessons)}"
        for idx, les in enumerate(lessons, start=1):
            expected_aid = f"cdl_d{snum}_{idx}"
            aid = les.get("audioId")
            assert aid == expected_aid, f"Expected audioId {expected_aid} on {tid}, got {aid}"
            assert aid not in lesson_audio_ids, f"Duplicate audioId {aid}"
            lesson_audio_ids.add(aid)
            lesson_tab_by_id[aid] = les["tabLabel"]
            for field in ("tabLabel", "headline", "script", "realExample", "examTrap", "rule"):
                assert isinstance(les.get(field), str) and les[field].strip(), f"Missing {field} on lesson {aid}"
            dt = les.get("decisionTable", [])
            assert isinstance(dt, list) and len(dt) >= 3, f"Lesson {aid} needs >=3 decisionTable rows"
            for row in dt:
                assert row.get("when") and row.get("pick") and row.get("avoid"), f"Incomplete decisionTable row on {aid}"
            gl = les.get("glossaryEn", [])
            assert isinstance(gl, list) and len(gl) >= 3, f"Lesson {aid} needs >=3 glossaryEn entries"
            for term in gl:
                assert term.get("en") and term.get("pt") and term.get("tip"), f"Incomplete glossaryEn entry on {aid}"
            lesson_total += 1
    assert lesson_total == 12, f"Expected 12 lessons, found {lesson_total}"

    for b in BOSS_ROSTER:
        assert b["audioId"] in lesson_audio_ids, f"Boss {b['bossKey']} references unknown audioId {b['audioId']}"

    # 5. Validate All 60 Questions (10 per domain, 4 multi-select)
    questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(questions) == 60, f"Expected 60 CDL questions, found {len(questions)}"

    seen_ids: set[str] = set()
    seen_prompts: set[str] = set()
    sec_counts: Counter[int] = Counter()
    lesson_counts: Counter[str] = Counter()
    multi_count = 0
    correct_pos_dist: Counter[str] = Counter()

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        assert qid == f"cdl_q{idx}", f"Expected sequential id cdl_q{idx}, got {qid}"
        assert qid not in seen_ids, f"Duplicate question id {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        assert tid in terr_by_id, f"Unknown territory {tid} on {qid}"
        assert q["sectionNumber"] == terr_by_id[tid]["sectionNumber"], f"sectionNumber mismatch on {qid}"
        assert q["bossKey"] == boss_by_terr[tid], f"bossKey mismatch on {qid}: {q['bossKey']} != {boss_by_terr[tid]}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q["audioId"].startswith(f"cdl_d{q['sectionNumber']}_"), f"audioId {q['audioId']} wrong domain on {qid}"
        assert q["audioTitle"] == lesson_tab_by_id[q["audioId"]], f"audioTitle mismatch on {qid}"

        assert q.get("primary") in VALID_RES_KEYS, f"Invalid primary on {qid}"
        assert q.get("secondary") in VALID_RES_KEYS, f"Invalid secondary on {qid}"
        assert q.get("weapon") in VALID_WEAPONS, f"Invalid weapon on {qid}"
        assert q.get("dept") and q.get("skillRef") and q.get("move"), f"Missing metadata on {qid}"

        prompt_en = q.get("prompt", "").strip()
        prompt_pt = q.get("promptPt", "").strip()
        assert prompt_en and prompt_pt, f"Missing EN/PT prompt on {qid}"
        assert prompt_en not in seen_prompts, f"Duplicate prompt on {qid}"
        seen_prompts.add(prompt_en)
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), f"Missing hint/exp/relic/relicTitle on {qid}"

        req = q.get("requiredSelections", 1)
        assert req in (1, 2), f"Unexpected requiredSelections={req} on {qid}"
        opts = q.get("opts", [])
        if req == 1:
            assert len(opts) == 4, f"Single-select {qid} should have 4 options, found {len(opts)}"
        else:
            assert len(opts) == 5, f"Multi-select {qid} should have 5 options, found {len(opts)}"
            assert "Select TWO" in prompt_en, f"Multi-select {qid} EN prompt must mention 'Select TWO'"
            multi_count += 1

        opt_ids = set()
        ok_opts = []
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in opt_ids, f"Invalid/duplicate option id on {qid}"
            opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if o.get("ok"):
                ok_opts.append(oid)
            else:
                assert isinstance(o.get("why"), str) and o["why"].strip(), f"{qid} wrong opt {oid} missing Portuguese 'why'"
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        for oid in ok_opts:
            correct_pos_dist[oid] += 1

        sec_counts[q["sectionNumber"]] += 1
        lesson_counts[q["audioId"]] += 1

    assert multi_count == 4, f"Expected exactly 4 multi-select questions, found {multi_count}"
    for snum in range(1, 7):
        assert sec_counts[snum] == 10, f"Domain {snum} has {sec_counts[snum]} questions, expected 10"

    # 6. Validate Simulado Config (50 Qs, 90 min, quotas [9,8,8,9,8,8])
    quotas = [
        {"sec": 1, "n": 9},
        {"sec": 2, "n": 8},
        {"sec": 3, "n": 8},
        {"sec": 4, "n": 9},
        {"sec": 5, "n": 8},
        {"sec": 6, "n": 8},
    ]
    assert sum(item["n"] for item in quotas) == 50, "Simulado quotas must sum to 50"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Domain {item['sec']} has fewer questions than quota!"

    res_meta = [
        {"key": "ethics", "icon": "🛡️", "name": "Zero Trust & ESG", "col": "#14B8A6"},
        {"key": "finops", "icon": "💰", "name": "FinOps & TCO", "col": "#F59E0B"},
        {"key": "velocity", "icon": "⚡", "name": "Modernização", "col": "#10B981"},
        {"key": "accuracy", "icon": "🎯", "name": "Dados & IA", "col": "#A855F7"},
    ]
    assert {r["key"] for r in res_meta} == VALID_RES_KEYS, "resMeta keys mismatch"

    pack = {
        "packId": "cdl-en-pt",
        "certId": "cdl",
        "certCode": "CDL",
        "certName": "Google Cloud Digital Leader",
        "shortName": "IMPÉRIO CDL · DIGITAL LEADER",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#38BDF8",
        "mapArtKey": "archipelago_pmle",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT",
        "examVersion": "2026 (6 Domínios)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Digital Leader Exam Guide (2026 Official 6-Domain Blueprint · 50–60 Qs · 90 min · US$ 99 · Valid 3 Years)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 50,
            "durationMin": 90,
            "weightsLabel": "17/16/16/17/17/17%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Despertar da Nuvem", "minRatio": 0, "badge": "Ágora CapEx → OpEx"},
            {"id": 2, "name": "Era II · Império de Dados & IA", "minRatio": 0.22, "badge": "Estuário BigQuery & Gemini"},
            {"id": 3, "name": "Era III · Fortaleza Cloud-Native", "minRatio": 0.50, "badge": "Bastião Zero Trust & Cloud Run"},
            {"id": 4, "name": "Era IV · Líder Digital Google Cloud", "minRatio": 0.78, "badge": "Maravilha FinOps & SRE"},
        ],
        "resMeta": res_meta,
        "officialExamSections": OFFICIAL_SECTIONS,
        "territories": territories,
        "briefings": BRIEFINGS,
        "bossRoster": BOSS_ROSTER,
        "questions": questions,
    }

    OUT_PACK.parent.mkdir(parents=True, exist_ok=True)
    OUT_PACK.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"Validated & wrote {OUT_PACK.relative_to(ROOT)} "
        f"({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select)\n"
        f"  By Domain: {dict(sorted(sec_counts.items()))}\n"
        f"  By Lesson: {dict(sorted(lesson_counts.items()))}\n"
        f"  Correct Option Distribution: {dict(sorted(correct_pos_dist.items()))}\n"
        f"  Lessons: {lesson_total} | Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)}\n"
        f"  Domain Weights Sum: {weight_sum}% | Simulado: {pack['simuladoConfig']['total']} Qs / {pack['simuladoConfig']['durationMin']} min"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
