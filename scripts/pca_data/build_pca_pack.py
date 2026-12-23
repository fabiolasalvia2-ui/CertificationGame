#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Compile, strictly validate, and write content/packs/pca-pack.json
for the Google Cloud Professional Cloud Architect (PCA, 2026 Blueprint).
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

OUT_PACK = ROOT / "content" / "packs" / "pca-pack.json"

EXPECTED_TERRITORIES = {
    "pca_design":        (1, 1, "#A855F7", 0.18, 0.28, "arena_pca_citadel",  "boss_pca"),
    "pca_infra":         (2, 2, "#38BDF8", 0.50, 0.28, "arena_ace_ops",      "boss_ace"),
    "pca_seguranca":     (3, 3, "#14B8A6", 0.82, 0.26, "arena_pcse_fortress","boss_pcse"),
    "pca_otimizacao":    (4, 4, "#F59E0B", 0.18, 0.72, "arena_pmle_serving", "boss_pmle_d4"),
    "pca_implementacao": (5, 5, "#10B981", 0.50, 0.72, "arena_pmle_mlops",   "boss_pmle_d5"),
    "pca_operacoes":     (6, 6, "#EC4899", 0.81, 0.68, "arena_pmle_monitor", "boss_pmle_d6"),
}

EXPECTED_SECTION_WEIGHTS = {1: 25, 2: 18, 3: 17, 4: 15, 5: 13, 6: 12}
EXPECTED_SECTION_COUNTS  = {1: 15, 2: 11, 3: 10, 4: 9,  5: 8,  6: 7}
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS  = {"trebuchet", "arrows", "lightning", "monk"}
VALID_SIGS     = {"horn", "shield", "lightning", "monk", "anvil"}
CASE_STUDIES   = (
    "EHR Healthcare",
    "Altostrat Media",
    "Cymbal Retail",
    "KnightMotives Automotive",
)


def validate_and_write_pack() -> None:
    # 1. Validate Official Sections
    assert len(OFFICIAL_SECTIONS) == 6, f"Expected 6 sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    for sec in OFFICIAL_SECTIONS:
        sn = sec["sectionNumber"]
        assert sec["weightPercent"] == EXPECTED_SECTION_WEIGHTS[sn], (
            f"Section {sn} weight {sec['weightPercent']} != {EXPECTED_SECTION_WEIGHTS[sn]}"
        )
        assert sec.get("categoryIds"), f"Missing categoryIds on section {sn}"
        assert sec.get("accentHex") and sec.get("summary") and sec.get("focus"), (
            f"Missing accentHex/summary/focus on section {sn}"
        )
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing xpMultiplier on section {sn}"

    # 2. Validate Territories & Coords & ArenaKeys
    assert len(TERRITORIES) == 6, f"Expected 6 territories, found {len(TERRITORIES)}"
    territories: list[dict] = []
    terr_to_sec: dict[str, int] = {}
    terr_to_boss: dict[str, str] = {}
    for t in TERRITORIES:
        tid = t["id"]
        assert tid in EXPECTED_TERRITORIES, f"Unexpected territory id: {tid}"
        exp_num, exp_sec, exp_col, exp_mx, exp_my, exp_arena, exp_boss = EXPECTED_TERRITORIES[tid]
        assert t["num"] == exp_num, f"{tid}: num={t['num']} != {exp_num}"
        assert t["sectionNumber"] == exp_sec, f"{tid}: sectionNumber={t['sectionNumber']} != {exp_sec}"
        assert t["col"].upper() == exp_col.upper(), f"{tid}: col={t['col']} != {exp_col}"
        assert (t["mx"], t["my"]) == (exp_mx, exp_my), f"{tid}: mx/my mismatch"
        assert (t["cx"], t["cy"], t["ex"], t["ey"]) == (0.18, 0.56, 0.79, 0.56), f"{tid}: cx/cy/ex/ey mismatch"
        assert t.get("arenaKey") == exp_arena, f"{tid}: arenaKey={t.get('arenaKey')} != {exp_arena}"
        terr_to_sec[tid] = exp_sec
        terr_to_boss[tid] = exp_boss
        territories.append(dict(t))

    # 3. Validate Briefings & 12 Lessons
    assert set(BRIEFINGS.keys()) == set(EXPECTED_TERRITORIES.keys()), "BRIEFINGS keys must match TERRITORIES"
    lesson_audio_ids: set[str] = set()
    lesson_audio_to_terr: dict[str, str] = {}
    code_lesson_count = 0
    briefings_blob = ""
    for tid, br in BRIEFINGS.items():
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        hint_id = br.get("hintAudioId", "")
        assert hint_id.startswith("hint_pca_"), f"Invalid hintAudioId {hint_id} on {tid}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 2, f"Territory {tid} must have 2 lessons, found {len(lessons)}"
        sec_num = terr_to_sec[tid]
        for idx, les in enumerate(lessons, start=1):
            aid = les.get("audioId")
            expected_aid = f"pca_d{sec_num}_{idx}"
            assert aid == expected_aid, f"{tid} lesson {idx}: audioId={aid} != {expected_aid}"
            assert aid not in lesson_audio_ids, f"Duplicate lesson audioId: {aid}"
            lesson_audio_ids.add(aid)
            lesson_audio_to_terr[aid] = tid
            for field in ("tabLabel", "headline", "script", "realExample", "examTrap", "rule"):
                assert les.get(field), f"Lesson {aid} missing {field}"
            assert len(les.get("decisionTable", [])) >= 3, f"Lesson {aid} needs >= 3 decisionTable rows"
            assert len(les.get("glossaryEn", [])) >= 3, f"Lesson {aid} needs >= 3 glossaryEn items"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Lesson {aid} missing codeLang"
                code_lesson_count += 1
            briefings_blob += f"\n{les['headline']}\n{les['script']}\n{les['realExample']}\n{les.get('codeSnippet','')}"

    lesson_total = len(lesson_audio_ids)
    assert lesson_total == 12, f"Expected 12 lessons, found {lesson_total}"
    for cs in CASE_STUDIES:
        assert cs in briefings_blob, f"Case study '{cs}' missing from BRIEFINGS lessons!"

    # 4. Validate Boss Roster
    assert len(BOSS_ROSTER) == 6, f"Expected 6 bosses, found {len(BOSS_ROSTER)}"
    boss_keys: set[str] = set()
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in terr_to_boss, f"Unknown boss territory {tid}"
        assert b["bossKey"] == terr_to_boss[tid], f"Boss key mismatch for {tid}: {b['bossKey']} != {terr_to_boss[tid]}"
        assert b["audioId"] in lesson_audio_ids, f"Boss {b['bossKey']} references unknown audioId {b['audioId']}"
        assert b["sig"] in VALID_SIGS, f"Boss {b['bossKey']} invalid sig {b['sig']}"
        boss_keys.add(b["bossKey"])
    assert len(boss_keys) == 6, "Duplicate bossKeys in BOSS_ROSTER"

    # 5. Validate All 60 Questions
    questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(questions) == 60, f"Expected 60 PCA questions, found {len(questions)}"

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    answer_dist: Counter[str] = Counter()
    case_study_counts: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        expected_qid = f"pca_q{idx}"
        assert qid == expected_qid, f"Expected question id {expected_qid}, got {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        assert tid in EXPECTED_TERRITORIES, f"Unknown territory {tid} on {qid}"
        assert q["sectionNumber"] == terr_to_sec[tid], f"{qid}: sectionNumber mismatch with terr {tid}"
        assert q["bossKey"] == terr_to_boss[tid], f"{qid}: bossKey mismatch with terr {tid}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert lesson_audio_to_terr[q["audioId"]] == tid, f"{qid}: audioId {q['audioId']} belongs to different terr"

        assert q["primary"] in VALID_RES_KEYS, f"{qid}: invalid primary {q['primary']}"
        assert q["secondary"] in VALID_RES_KEYS, f"{qid}: invalid secondary {q['secondary']}"
        assert q["weapon"] in VALID_WEAPONS, f"{qid}: invalid weapon {q['weapon']}"
        assert q["sig"] in VALID_SIGS, f"{qid}: invalid sig {q['sig']}"
        assert q.get("enemy") and q["enemy"].get("name"), f"{qid}: missing enemy object"

        for field in ("dept", "skillRef", "move", "audioTitle", "prompt", "promptPt", "hint", "exp", "relic", "relicTitle"):
            assert q.get(field), f"{qid}: missing {field}"
        assert q.get("tags") and isinstance(q["tags"], list), f"{qid}: missing tags list"

        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"{qid}: missing codeLang for codeSnippet"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        assert len(opts) >= 4, f"{qid}: fewer than 4 options"
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
            assert "TWO" in q["prompt"].upper() and "DUAS" in q["promptPt"].upper(), (
                f"{qid}: multi-select prompt should clearly indicate Select TWO / Selecione DUAS"
            )
            answer_dist["+".join(o["id"] for o in ok_opts)] += 1
        else:
            answer_dist[ok_opts[0]["id"]] += 1

        opt_ids: set[str] = set()
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in opt_ids, f"{qid}: missing/duplicate option id {oid}"
            opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if not o.get("ok"):
                assert o.get("why"), f"{qid} wrong opt {oid} missing Portuguese 'why'"

        for cs in CASE_STUDIES:
            if cs in q["prompt"] or cs in q["dept"]:
                case_study_counts[cs] += 1

        sec_counts[q["sectionNumber"]] += 1

    assert dict(sec_counts) == EXPECTED_SECTION_COUNTS, (
        f"Section distribution mismatch: got {dict(sorted(sec_counts.items()))}, expected {EXPECTED_SECTION_COUNTS}"
    )
    assert multi_count == 5, f"Expected exactly 5 multi-select questions, found {multi_count}"
    assert code_q_count >= 10, f"Expected >= 10 questions with code snippets, found {code_q_count}"
    total_case_qs = sum(case_study_counts.values())
    assert total_case_qs >= 14, f"Expected >= 14 case study questions, found {total_case_qs}"
    for cs in CASE_STUDIES:
        assert case_study_counts[cs] >= 3, f"Case study '{cs}' has only {case_study_counts[cs]} questions"

    # 6. Validate Simulado Configuration (50 Qs, 120 min, 25/18/17/15/13/12%)
    quotas = [
        {"sec": 1, "n": 13},
        {"sec": 2, "n": 9},
        {"sec": 3, "n": 8},
        {"sec": 4, "n": 8},
        {"sec": 5, "n": 6},
        {"sec": 6, "n": 6},
    ]
    assert sum(item["n"] for item in quotas) == 50, "Simulado quotas must sum to 50"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], (
            f"Section {item['sec']} has {sec_counts[item['sec']]} Qs, fewer than quota {item['n']}"
        )

    pack = {
        "packId": "pca-en-pt",
        "certId": "pca",
        "certCode": "PCA",
        "certName": "Professional Cloud Architect",
        "shortName": "IMPÉRIO PCA · CLOUD ARCHITECT",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#A855F7",
        "mapArtKey": "archipelago_pmle",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 🏗️ Terraform/YAML & 4 Case Studies 2026",
        "examVersion": "2026 (6 Seções + 4 Case Studies)",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Professional Cloud Architect Exam Guide (2026 · 6 Sections · EHR Healthcare, Altostrat Media, Cymbal Retail & KnightMotives Automotive)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 50,
            "durationMin": 120,
            "weightsLabel": "25/18/17/15/13/12%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Fundações Multi-Região", "minRatio": 0, "badge": "Cidadela de Arquitetura"},
            {"id": 2, "name": "Era II · Pontes Híbridas & Zero-Trust", "minRatio": 0.22, "badge": "Bastião Interconnect & VPC-SC"},
            {"id": 3, "name": "Era III · FinOps, Migração & Frotas", "minRatio": 0.50, "badge": "Forja Terraform & DMS"},
            {"id": 4, "name": "Era IV · Mestre PCA Google Cloud", "minRatio": 0.78, "badge": "Maravilha SRE & Case Studies"},
        ],
        "resMeta": [
            {"key": "ethics",   "icon": "🛡️", "name": "Zero-Trust & Compliance", "col": "#14b8a6"},
            {"key": "finops",   "icon": "💰", "name": "FinOps & TCO",            "col": "#f59e0b"},
            {"key": "velocity", "icon": "⚡", "name": "Escala & Migração",       "col": "#38bdf8"},
            {"key": "accuracy", "icon": "🏛️", "name": "Arquitetura & SRE",       "col": "#a855f7"},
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
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with Terraform/YAML/gcloud/SQL code)\n"
        f"  By Section: {dict(sorted(sec_counts.items()))}\n"
        f"  Case Study Questions ({total_case_qs}): {dict(case_study_counts)}\n"
        f"  Answer Distribution: {dict(sorted(answer_dist.items()))}\n"
        f"  Lessons: {lesson_total} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Simulado: 50 Qs / 120 min"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
