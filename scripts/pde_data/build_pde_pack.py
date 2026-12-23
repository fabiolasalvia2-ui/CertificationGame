#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/pde-pack.json
for Google Cloud Professional Data Engineer (PDE, 2026 Official 4-Section Exam Guide).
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

OUT_PACK = ROOT / "content" / "packs" / "pde-pack.json"

EXPECTED_TERRITORY_SPEC = {
    "pde_design": {
        "num": 1,
        "sectionNumber": 1,
        "col": "#06B6D4",
        "mx": 0.27,
        "my": 0.27,
        "arenaKey": "arena_pde_stream",
        "bossKey": "boss_pde",
    },
    "pde_ingestao": {
        "num": 2,
        "sectionNumber": 2,
        "col": "#38BDF8",
        "mx": 0.74,
        "my": 0.27,
        "arenaKey": "arena_pmle_dados",
        "bossKey": "boss_pmle_d2",
    },
    "pde_storage": {
        "num": 3,
        "sectionNumber": 3,
        "col": "#A855F7",
        "mx": 0.27,
        "my": 0.73,
        "arenaKey": "arena_pmle_lowcode",
        "bossKey": "boss_pmle_d1",
    },
    "pde_analise_gov": {
        "num": 4,
        "sectionNumber": 4,
        "col": "#10B981",
        "mx": 0.73,
        "my": 0.73,
        "arenaKey": "arena_pmle_mlops",
        "bossKey": "boss_pmle_d5",
    },
}

EXPECTED_SECTION_COUNTS = {1: 13, 2: 16, 3: 13, 4: 18}
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"arrows", "lightning", "monk", "trebuchet"}
VALID_SIGS = {"horn", "lightning", "shield", "monk", "anvil"}


def validate_and_write_pack() -> None:
    # 1. Validate official sections
    assert len(OFFICIAL_SECTIONS) == 4, f"Expected 4 sections, found {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    for idx, sec in enumerate(OFFICIAL_SECTIONS, start=1):
        assert sec["sectionNumber"] == idx, f"Section index mismatch: {sec}"
        assert sec.get("categoryIds"), f"Missing categoryIds on section {idx}"
        assert sec.get("accentHex") and sec.get("summary") and sec.get("focus"), (
            f"Missing accentHex/summary/focus on section {idx}"
        )
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing xpMultiplier on section {idx}"

    # 2. Validate territories & coords
    assert len(TERRITORIES) == 4, f"Expected 4 territories, found {len(TERRITORIES)}"
    territories = []
    terr_by_id = {}
    for t in TERRITORIES:
        tc = dict(t)
        tid = tc["id"]
        assert tid in EXPECTED_TERRITORY_SPEC, f"Unexpected territory id: {tid}"
        spec = EXPECTED_TERRITORY_SPEC[tid]
        assert tc["num"] == spec["num"], f"num mismatch on {tid}"
        assert tc["sectionNumber"] == spec["sectionNumber"], f"sectionNumber mismatch on {tid}"
        assert tc["col"] == spec["col"], f"col mismatch on {tid}"
        assert tc["mx"] == spec["mx"] and tc["my"] == spec["my"], f"mx/my mismatch on {tid}"
        assert tc["cx"] == 0.18 and tc["cy"] == 0.56 and tc["ex"] == 0.79 and tc["ey"] == 0.56, (
            f"cx/cy/ex/ey mismatch on {tid}"
        )
        assert tc.get("arenaKey") == spec["arenaKey"], f"arenaKey mismatch on {tid}"
        for coord_k in ("mx", "my", "cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on {tid}"
        territories.append(tc)
        terr_by_id[tid] = tc

    # 3. Validate boss roster
    assert len(BOSS_ROSTER) == 4, f"Expected 4 bosses, found {len(BOSS_ROSTER)}"
    boss_by_terr = {}
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in EXPECTED_TERRITORY_SPEC, f"Unknown boss territory {tid}"
        assert b["bossKey"] == EXPECTED_TERRITORY_SPEC[tid]["bossKey"], f"bossKey mismatch on {tid}"
        assert b["sig"] in VALID_SIGS, f"Invalid sig {b['sig']} on boss {b['bossKey']}"
        boss_by_terr[tid] = b
    boss_keys = {b["bossKey"] for b in BOSS_ROSTER}

    # 4. Validate briefings & 12 lessons
    assert set(BRIEFINGS.keys()) == set(terr_by_id.keys()), "BRIEFINGS keys must match TERRITORIES"
    lesson_audio_ids: set[str] = set()
    expected_audio_ids = {f"pde_d{s}_{l}" for s in range(1, 5) for l in range(1, 4)}
    code_lesson_count = 0
    for tid, br in BRIEFINGS.items():
        assert br.get("sectionBadge"), f"Missing sectionBadge on {tid}"
        assert str(br.get("hintAudioId", "")).startswith("hint_pde_"), f"Invalid hintAudioId on {tid}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 3, f"Territory {tid} must have 3 lessons, found {len(lessons)}"
        for les in lessons:
            aid = les.get("audioId")
            assert aid and aid not in lesson_audio_ids, f"Invalid or duplicate lesson audioId: {aid}"
            lesson_audio_ids.add(aid)
            for req_field in ("tabLabel", "headline", "script", "realExample", "decisionTable", "glossaryEn", "examTrap", "rule"):
                assert les.get(req_field), f"Missing {req_field} on lesson {aid}"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Missing codeLang on lesson {aid}"
                code_lesson_count += 1
    assert lesson_audio_ids == expected_audio_ids, (
        f"Lesson audioIds mismatch. Missing: {expected_audio_ids - lesson_audio_ids}"
    )

    # 5. Validate all 60 questions (deterministically balancing option positions a..e)
    rng = random.Random(202604)
    raw_questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(raw_questions) == 60, f"Expected 60 PDE questions, found {len(raw_questions)}"

    questions = []
    for rq in raw_questions:
        qc = dict(rq)
        shuffled_opts = [dict(o) for o in rq.get("opts", [])]
        rng.shuffle(shuffled_opts)
        for opt_idx, o in enumerate(shuffled_opts):
            o["id"] = chr(ord("a") + opt_idx)
        qc["opts"] = shuffled_opts
        questions.append(qc)

    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    opt_pos_counts: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        assert qid == f"pde_q{idx}", f"Expected sequential id pde_q{idx}, got {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)

        tid = q["terr"]
        assert tid in terr_by_id, f"Unknown territory {tid} on {qid}"
        assert q["sectionNumber"] == terr_by_id[tid]["sectionNumber"], f"sectionNumber mismatch on {qid}"
        assert q["bossKey"] in boss_keys and q["bossKey"] == boss_by_terr[tid]["bossKey"], (
            f"bossKey mismatch on {qid}"
        )
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q.get("audioTitle"), f"Missing audioTitle on {qid}"
        assert q["primary"] in VALID_RES_KEYS and q["secondary"] in VALID_RES_KEYS, (
            f"Invalid primary/secondary resource key on {qid}"
        )
        assert q["weapon"] in VALID_WEAPONS, f"Invalid weapon on {qid}"
        assert q["sig"] in VALID_SIGS, f"Invalid sig on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), (
            f"Missing hint/exp/relic/relicTitle on {qid}"
        )
        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        assert len(opts) >= (5 if req > 1 else 4), f"{qid}: insufficient options ({len(opts)})"
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
        seen_opt_ids: set[str] = set()
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in seen_opt_ids, f"{qid}: duplicate/missing opt id {oid}"
            seen_opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if o.get("ok"):
                opt_pos_counts[oid] += 1
            else:
                assert o.get("why"), f"{qid} wrong opt {oid} missing Portuguese 'why'"

        sec_counts[q["sectionNumber"]] += 1

    assert dict(sorted(sec_counts.items())) == EXPECTED_SECTION_COUNTS, (
        f"Section question counts mismatch: got {dict(sorted(sec_counts.items()))}, "
        f"expected {EXPECTED_SECTION_COUNTS}"
    )
    assert multi_count == 4, f"Expected 4 multi-select questions, found {multi_count}"
    assert code_q_count >= 16, f"Expected >= 16 code-snippet questions, found {code_q_count}"

    # 6. Simulado configuration (50 questions, 120 min, 22/26/22/30% -> [11, 13, 11, 15])
    quotas = [
        {"sec": 1, "n": 11},
        {"sec": 2, "n": 13},
        {"sec": 3, "n": 11},
        {"sec": 4, "n": 15},
    ]
    assert sum(item["n"] for item in quotas) == 50, "Simulado quotas must sum to 50"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Section {item['sec']} has fewer questions than quota!"

    res_meta = [
        {"key": "ethics", "icon": "🛡️", "name": "Governança & DLP", "col": "#10b981"},
        {"key": "finops", "icon": "💰", "name": "FinOps & Slots", "col": "#f59e0b"},
        {"key": "velocity", "icon": "⚡", "name": "Streaming & Escala", "col": "#38bdf8"},
        {"key": "accuracy", "icon": "🎯", "name": "Qualidade & SQL", "col": "#a855f7"},
    ]
    assert {r["key"] for r in res_meta} == VALID_RES_KEYS

    pack = {
        "packId": "pde-en-pt",
        "certId": "pde",
        "certCode": "PDE",
        "certName": "Professional Data Engineer",
        "shortName": "IMPÉRIO PDE · DATA ENGINEER",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#06B6D4",
        "mapArtKey": "archipelago_gcp_4",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código SQL/Beam",
        "examVersion": "2026",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Professional Data Engineer Exam Guide (2026 · 4 Sections · Lakehouse, Dataflow, BigQuery & Dataplex)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 50,
            "durationMin": 120,
            "weightsLabel": "22/26/22/30%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Forja do Lakehouse & CDC", "minRatio": 0, "badge": "Arquipélago BigLake"},
            {"id": 2, "name": "Era II · Correntes do Streaming", "minRatio": 0.22, "badge": "Cataratas Pub/Sub & Beam"},
            {"id": 3, "name": "Era III · Cofre de Petabytes", "minRatio": 0.50, "badge": "Bastilha BigQuery & Bigtable"},
            {"id": 4, "name": "Era IV · Mestre PDE Google Cloud", "minRatio": 0.78, "badge": "Maravilha Dataplex & IA"},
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
        f"\n✅ Validated & wrote {OUT_PACK.relative_to(ROOT)} "
        f"({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with SQL/Beam/YAML/CLI code)\n"
        f"  By Section: {dict(sorted(sec_counts.items()))}\n"
        f"  Correct Opt Distribution: {dict(sorted(opt_pos_counts.items()))}\n"
        f"  Lessons: {len(lesson_audio_ids)} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)} | Simulado: 50 Qs / 120 min (11/13/11/15)"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
