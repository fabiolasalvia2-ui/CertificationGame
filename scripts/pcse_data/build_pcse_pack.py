#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/pcse-pack.json
for the Google Cloud Professional Cloud Security Engineer (PCSE, 2026 5-Section Exam Guide).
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

OUT_PACK = ROOT / "content" / "packs" / "pcse-pack.json"

EXPECTED_TERRITORIES = {
    "pcse_acesso":     {"num": 1, "sec": 1, "mx": 0.18, "my": 0.28, "arenaKey": "arena_pcse_fortress", "bossKey": "boss_pcse"},
    "pcse_rede":       {"num": 2, "sec": 2, "mx": 0.50, "my": 0.28, "arenaKey": "arena_pca_citadel",   "bossKey": "boss_pca"},
    "pcse_dados":      {"num": 3, "sec": 3, "mx": 0.82, "my": 0.28, "arenaKey": "arena_pmle_dados",    "bossKey": "boss_pmle_d2"},
    "pcse_operacoes":  {"num": 4, "sec": 4, "mx": 0.31, "my": 0.71, "arenaKey": "arena_pmle_monitor",  "bossKey": "boss_pmle_d6"},
    "pcse_compliance": {"num": 5, "sec": 5, "mx": 0.67, "my": 0.71, "arenaKey": "arena_etica_seguranca", "bossKey": "boss_q10"},
}

EXPECTED_SEC_COUNTS = {1: 14, 2: 13, 3: 12, 4: 12, 5: 9}
VALID_RES_KEYS = {"ethics", "finops", "velocity", "accuracy"}
VALID_WEAPONS = {"trebuchet", "arrows", "lightning", "monk"}


def validate_and_write_pack() -> None:
    # 1. Validate Official Sections (5 sections summing to 100%)
    assert len(OFFICIAL_SECTIONS) == 5, f"Expected 5 official sections, got {len(OFFICIAL_SECTIONS)}"
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    for sec in OFFICIAL_SECTIONS:
        assert sec.get("categoryIds"), f"Missing categoryIds on section {sec['sectionNumber']}"
        assert sec.get("accentHex") and sec.get("summary"), f"Missing accentHex/summary on section {sec['sectionNumber']}"
        assert isinstance(sec.get("xpMultiplier"), (int, float)), f"Missing xpMultiplier on section {sec['sectionNumber']}"

    # 2. Validate Territories (5 islands with exact minimap/arena coordinates & arenaKey)
    assert len(TERRITORIES) == 5, f"Expected 5 territories, got {len(TERRITORIES)}"
    territories = []
    for t in TERRITORIES:
        tid = t["id"]
        assert tid in EXPECTED_TERRITORIES, f"Unexpected territory id: {tid}"
        exp = EXPECTED_TERRITORIES[tid]
        tc = dict(t)
        assert tc["num"] == exp["num"], f"{tid}: num mismatch"
        assert tc["sectionNumber"] == exp["sec"], f"{tid}: sectionNumber mismatch"
        assert tc["mx"] == exp["mx"] and tc["my"] == exp["my"], f"{tid}: minimap coords mismatch"
        assert tc["cx"] == 0.18 and tc["cy"] == 0.56, f"{tid}: castle coords mismatch"
        assert tc["ex"] == 0.79 and tc["ey"] == 0.56, f"{tid}: enemy coords mismatch"
        assert tc.get("arenaKey") == exp["arenaKey"], f"{tid}: arenaKey mismatch ({tc.get('arenaKey')})"
        territories.append(tc)

    # 3. Validate Boss Roster (5 bosses)
    assert len(BOSS_ROSTER) == 5, f"Expected 5 bosses, got {len(BOSS_ROSTER)}"
    boss_keys = set()
    for b in BOSS_ROSTER:
        tid = b["terr"]
        assert tid in EXPECTED_TERRITORIES, f"Boss references unknown territory {tid}"
        assert b["bossKey"] == EXPECTED_TERRITORIES[tid]["bossKey"], f"BossKey mismatch for {tid}"
        boss_keys.add(b["bossKey"])

    # 4. Validate Briefings & 15 Lessons (3 per island, pcse_d1_1..pcse_d5_3, hint_pcse_*)
    expected_audio_ids = {f"pcse_d{s}_{i}" for s in range(1, 6) for i in range(1, 4)}
    lesson_audio_ids: set[str] = set()
    code_lesson_count = 0
    for tc in territories:
        tid = tc["id"]
        assert tid in BRIEFINGS, f"Missing briefing for territory {tid}"
        br = BRIEFINGS[tid]
        assert br.get("hintAudioId", "").startswith("hint_pcse_"), f"Invalid hintAudioId on {tid}"
        lessons = br.get("lessons", [])
        assert len(lessons) == 3, f"Expected 3 lessons on {tid}, found {len(lessons)}"
        for les in lessons:
            aid = les["audioId"]
            assert aid not in lesson_audio_ids, f"Duplicate lesson audioId: {aid}"
            lesson_audio_ids.add(aid)
            for req_field in ("tabLabel", "headline", "script", "realExample", "decisionTable", "glossaryEn", "examTrap", "rule"):
                assert les.get(req_field), f"Lesson {aid} missing required field '{req_field}'"
            if les.get("codeSnippet"):
                assert les.get("codeLang"), f"Lesson {aid} has codeSnippet without codeLang"
                code_lesson_count += 1
    assert lesson_audio_ids == expected_audio_ids, (
        f"Lesson audioIds mismatch: missing={expected_audio_ids - lesson_audio_ids}, "
        f"extra={lesson_audio_ids - expected_audio_ids}"
    )

    # 5. Validate all 60 Questions
    questions = [*QUESTIONS_PART1, *QUESTIONS_PART2]
    assert len(questions) == 60, f"Expected 60 PCSE questions, found {len(questions)}"

    terr_ids = {t["id"] for t in territories}
    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    single_opt_dist: Counter[str] = Counter()
    multi_count = 0
    code_q_count = 0

    for idx, q in enumerate(questions, start=1):
        qid = q["id"]
        assert qid == f"pcse_q{idx}", f"Expected sequential id pcse_q{idx}, found {qid}"
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)
        assert q["terr"] in terr_ids, f"Unknown territory {q['terr']} on {qid}"
        assert q["bossKey"] in boss_keys, f"Unknown bossKey {q['bossKey']} on {qid}"
        assert q["bossKey"] == EXPECTED_TERRITORIES[q["terr"]]["bossKey"], f"Mismatched bossKey on {qid}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q["primary"] in VALID_RES_KEYS and q["secondary"] in VALID_RES_KEYS, f"Invalid primary/secondary on {qid}"
        assert q["weapon"] in VALID_WEAPONS, f"Invalid weapon '{q['weapon']}' on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic") and q.get("relicTitle"), (
            f"Missing hint/exp/relic/relicTitle on {qid}"
        )
        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1

        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        assert len(opts) >= 4, f"{qid}: expected >= 4 options, found {len(opts)}"
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
            assert "Select TWO" in q["prompt"], f"{qid}: multi-select prompt should specify 'Select TWO'"
        else:
            single_opt_dist[ok_opts[0]["id"]] += 1

        opt_ids = set()
        for o in opts:
            oid = o.get("id")
            assert oid and oid not in opt_ids, f"{qid}: duplicate/missing option id {oid}"
            opt_ids.add(oid)
            assert o.get("t") and o.get("tPt"), f"{qid} opt {oid} missing EN/PT text"
            if not o.get("ok"):
                assert o.get("why"), f"{qid} wrong opt {oid} missing Portuguese 'why'"
        sec_counts[q["sectionNumber"]] += 1

    assert dict(sorted(sec_counts.items())) == EXPECTED_SEC_COUNTS, (
        f"Section question distribution {dict(sorted(sec_counts.items()))} != {EXPECTED_SEC_COUNTS}"
    )
    assert multi_count == 5, f"Expected exactly 5 multi-select questions, found {multi_count}"
    assert code_q_count >= 14, f"Expected >= 14 code snippet questions, found {code_q_count}"

    # 6. Validate Simulado Configuration (50 Qs · 120 min · 24/22/20/20/14% -> 12/11/10/10/7)
    quotas = [
        {"sec": 1, "n": 12},
        {"sec": 2, "n": 11},
        {"sec": 3, "n": 10},
        {"sec": 4, "n": 10},
        {"sec": 5, "n": 7},
    ]
    assert sum(item["n"] for item in quotas) == 50, "Simulado quotas must sum to 50"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Section {item['sec']} has fewer questions than simulado quota!"

    pack = {
        "packId": "pcse-en-pt",
        "certId": "pcse",
        "certCode": "PCSE",
        "certName": "Professional Cloud Security Engineer",
        "shortName": "IMPÉRIO PCSE · SECURITY ENGINEER",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#14B8A6",
        "mapArtKey": "archipelago_gcp_5",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código IAM/YAML/gcloud",
        "examVersion": "2026",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Professional Cloud Security Engineer Exam Guide (2026 · 5 Official Sections · 50–60 Qs · 120 min · US$ 200)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 50,
            "durationMin": 120,
            "weightsLabel": "24/22/20/20/14%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Fortaleza Zero Trust", "minRatio": 0, "badge": "Bastião IAM & IAP"},
            {"id": 2, "name": "Era II · Domo de Perímetros", "minRatio": 0.22, "badge": "Cidadela VPC-SC & Cloud Armor"},
            {"id": 3, "name": "Era III · Cofre Criptográfico", "minRatio": 0.50, "badge": "Santuário KMS, DLP & SecOps"},
            {"id": 4, "name": "Era IV · Mestre PCSE Google Cloud", "minRatio": 0.78, "badge": "Égide Sovereign & Model Armor"},
        ],
        "resMeta": [
            {"key": "ethics", "icon": "🛡️", "name": "Zero Trust & SAIF", "col": "#14b8a6"},
            {"key": "finops", "icon": "💰", "name": "Eficiência SecOps", "col": "#f59e0b"},
            {"key": "velocity", "icon": "⚡", "name": "Resposta & Agilidade", "col": "#38bdf8"},
            {"key": "accuracy", "icon": "🎯", "name": "Precisão Defensiva", "col": "#a855f7"},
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
        f"\nValidated & wrote {OUT_PACK.relative_to(ROOT)} "
        f"({OUT_PACK.stat().st_size / 1024:.1f} KB)\n"
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with IAM/YAML/CEL/gcloud snippets)\n"
        f"  By Section: {dict(sorted(sec_counts.items()))}\n"
        f"  Single-select correct option distribution: {dict(sorted(single_opt_dist.items()))}\n"
        f"  Lessons: {len(lesson_audio_ids)} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)}"
    )


def main() -> int:
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
