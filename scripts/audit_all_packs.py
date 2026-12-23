#!/usr/bin/env python3
"""
Global Cross-Pack Integrity Audit & ElevenLabs Audio Credit Estimator
for Jogo da Certificacao (All 12 Certifications: 7 Google Cloud + 5 Anthropic Claude).
"""

import json
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART_DIR = os.path.join(ROOT, "public", "assets", "empires")

PACK_SPECS = [
    ("gail",   "GAIL",   "google_cloud", "content/gail-pack.json",          96, False, True),
    ("ccao_f", "CCAO-F", "anthropic",    "content/packs/ccao_f-pack.json",  80, True,  True),
    ("ccar_f", "CCAR-F", "anthropic",    "content/packs/ccar_f-pack.json",  60, True,  False),
    ("ccar_p", "CCAR-P", "anthropic",    "content/packs/ccar_p-pack.json",  60, True,  False),
    ("ccdv_f", "CCDV-F", "anthropic",    "content/packs/ccdv_f-pack.json",  60, True,  False),
    ("ccdv_p", "CCDV-P", "anthropic",    "content/packs/ccdv_p-pack.json",  60, True,  False),
    ("cdl",    "CDL",    "google_cloud", "content/packs/cdl-pack.json",     60, True,  False),
    ("ace",    "ACE",    "google_cloud", "content/packs/ace-pack.json",     60, True,  False),
    ("pca",    "PCA",    "google_cloud", "content/packs/pca-pack.json",     60, True,  False),
    ("pmle",   "PMLE",   "google_cloud", "content/packs/pmle-pack.json",    84, True,  False),
    ("pde",    "PDE",    "google_cloud", "content/packs/pde-pack.json",     60, True,  False),
    ("pcse",   "PCSE",   "google_cloud", "content/packs/pcse-pack.json",    60, True,  False),
]


def art_exists(key: str) -> bool:
    return bool(key) and os.path.isfile(os.path.join(ART_DIR, f"{key}.webp"))


def main():
    errors = []
    warnings = []
    global_q_ids = set()
    summary_rows = []
    audio_rows = []

    total_qs = 0
    total_lessons = 0
    total_islands = 0

    for cert_id, code, provider, rel_path, expected_qs, expect_bilingual, has_audio in PACK_SPECS:
        full_path = os.path.join(ROOT, rel_path)
        if not os.path.isfile(full_path):
            errors.append(f"[{code}] MISSING pack file: {rel_path}")
            continue

        with open(full_path, "r", encoding="utf-8") as f:
            pack = json.load(f)

        territories = pack.get("territories") or []
        sections = pack.get("officialExamSections") or []
        briefings = pack.get("briefings") or {}
        questions = pack.get("questions") or []
        boss_roster = pack.get("bossRoster") or {}
        simulado = pack.get("simuladoConfig") or {}

        map_key = pack.get("mapArtKey") or ("archipelago_map" if cert_id == "gail" else None)
        if not art_exists(map_key):
            errors.append(f"[{code}] Missing mapArtKey asset: {map_key}.webp")

        if len(questions) != expected_qs:
            errors.append(f"[{code}] Expected {expected_qs} questions, found {len(questions)}")

        # Check sections
        sec_nums = set()
        if not sections:
            errors.append(f"[{code}] Missing officialExamSections")
        else:
            w_sum = sum(s.get("weightPercent", 0) for s in sections)
            if abs(w_sum - 100) > 1.5:
                errors.append(f"[{code}] Section weights sum to {w_sum} (expected ~100)")
            for s in sections:
                sec_nums.add(s.get("sectionNumber"))
                for req_k in ("sectionNumber", "title", "weightPercent", "categoryIds", "accentHex", "summary", "xpMultiplier"):
                    if req_k not in s or (req_k == "categoryIds" and not s[req_k]):
                        errors.append(f"[{code}] Section {s.get('sectionNumber')} missing {req_k}")

        # Check territories
        terr_ids = set()
        for t in territories:
            tid = t.get("id")
            terr_ids.add(tid)
            for coord in ("mx", "my", "cx", "cy", "ex", "ey"):
                val = t.get(coord)
                if not isinstance(val, (int, float)) or not math.isfinite(val):
                    errors.append(f"[{code}] Territory {tid} invalid coord {coord}={val!r}")
            arena_key = t.get("arenaKey") or f"arena_{tid}"
            if not art_exists(arena_key):
                errors.append(f"[{code}] Territory {tid} missing arena art: {arena_key}.webp")

        # Check section categoryIds match real territories
        for s in sections:
            for cid in (s.get("categoryIds") or []):
                if cid not in terr_ids:
                    errors.append(f"[{code}] Section {s.get('sectionNumber')} references unknown categoryId={cid}")

        # Check bossRoster art keys
        if isinstance(boss_roster, dict):
            for bk, bval in boss_roster.items():
                art_k = (bval.get("artKey") if isinstance(bval, dict) else None) or bk
                if not art_exists(art_k):
                    errors.append(f"[{code}] bossRoster[{bk}] missing art: {art_k}.webp")

        # Check briefings & count lessons + audio chars
        lesson_ids = set()
        lesson_count = 0
        lesson_chars = 0
        for tid, b in briefings.items():
            if tid not in terr_ids:
                errors.append(f"[{code}] Briefing key {tid} not in territories")
            for les in b.get("lessons", []):
                lid = les.get("audioId") or les.get("id")
                if lid:
                    lesson_ids.add(lid)
                lesson_count += 1
                script = les.get("script") or ""
                lesson_chars += len(script)
                if not script.strip():
                    errors.append(f"[{code}] Empty script on lesson {lid}")

        # Check questions
        sec_q_counts = {}
        local_q_ids = set()
        multi_count = 0
        code_q_count = 0
        for q in questions:
            qid = q.get("id")
            if qid in local_q_ids:
                errors.append(f"[{code}] Duplicate local question id: {qid}")
            local_q_ids.add(qid)
            gkey = f"{cert_id}:{qid}"
            if gkey in global_q_ids:
                errors.append(f"[{code}] Duplicate global question id: {gkey}")
            global_q_ids.add(gkey)

            terr = q.get("terr")
            if terr not in terr_ids:
                errors.append(f"[{code}] Q {qid} unknown terr={terr}")
            snum = q.get("sectionNumber")
            if snum not in sec_nums:
                errors.append(f"[{code}] Q {qid} unknown sectionNumber={snum}")
            sec_q_counts[snum] = sec_q_counts.get(snum, 0) + 1

            bkey = q.get("bossKey")
            if bkey and not art_exists(bkey):
                errors.append(f"[{code}] Q {qid} missing bossKey art: {bkey}.webp")

            aid = q.get("audioId")
            if aid and aid not in lesson_ids and cert_id != "gail":
                errors.append(f"[{code}] Q {qid} audioId={aid} not found in briefings lessons")

            if q.get("codeSnippet"):
                code_q_count += 1

            opts = q.get("opts") or []
            req_sel = q.get("requiredSelections") or 1
            correct_opts = [o for o in opts if o.get("ok")]
            if req_sel > 1:
                multi_count += 1
            if len(correct_opts) != req_sel:
                errors.append(f"[{code}] Q {qid} has {len(correct_opts)} correct opts, expected {req_sel}")

            if expect_bilingual:
                if not (q.get("promptPt") or "").strip():
                    errors.append(f"[{code}] Q {qid} missing promptPt")
            for o in opts:
                if expect_bilingual and not (o.get("tPt") or "").strip():
                    errors.append(f"[{code}] Q {qid} opt {o.get('id')} missing tPt")
                if not o.get("ok") and not (o.get("why") or "").strip():
                    errors.append(f"[{code}] Q {qid} wrong opt {o.get('id')} missing why")

        # Check simulado quotas
        if simulado:
            quotas = simulado.get("quotas") or []
            qsum = sum(item.get("n", 0) for item in quotas)
            if simulado.get("total") and qsum != simulado["total"]:
                errors.append(f"[{code}] Simulado quotas sum {qsum} != total {simulado['total']}")
            for item in quotas:
                snum = item.get("sec")
                need = item.get("n", 0)
                have = sec_q_counts.get(snum, 0)
                if have < need:
                    errors.append(f"[{code}] Simulado sec {snum} needs {need} Qs, pack only has {have}")

        total_qs += len(questions)
        total_lessons += lesson_count
        total_islands += len(territories)

        summary_rows.append({
            "code": code,
            "provider": provider,
            "islands": len(territories),
            "sections": len(sections),
            "lessons": lesson_count,
            "questions": len(questions),
            "multi": multi_count,
            "codeQs": code_q_count,
            "kb": round(os.path.getsize(full_path) / 1024, 1),
        })

        est_hint_chars = len(territories) * 230
        audio_rows.append({
            "code": code,
            "provider": provider,
            "recorded": has_audio,
            "lessons": lesson_count,
            "islands": len(territories),
            "lesson_chars": lesson_chars,
            "est_hint_chars": est_hint_chars,
            "total_chars": lesson_chars + est_hint_chars,
            "total_clips": lesson_count + len(territories),
        })

    print("=" * 94)
    print("JOGO DA CERTIFICACAO — GLOBAL 12-TRACK INTEGRITY AUDIT")
    print("=" * 94)
    print(f"{'TRACK':<8} {'PROVIDER':<13} {'ISLANDS':>7} {'SECS':>5} {'LESSONS':>8} {'QS':>5} {'MULTI':>6} {'CODE_Q':>7} {'SIZE_KB':>8}")
    print("-" * 94)
    for r in summary_rows:
        print(f"{r['code']:<8} {r['provider']:<13} {r['islands']:>7} {r['sections']:>5} {r['lessons']:>8} {r['questions']:>5} {r['multi']:>6} {r['codeQs']:>7} {r['kb']:>8.1f}")
    print("-" * 94)
    print(f"{'TOTAL':<8} {'12 TRACKS':<13} {total_islands:>7} {'-':>5} {total_lessons:>8} {total_qs:>5}")
    print()

    print("=" * 94)
    print("ELEVENLABS CREDIT ESTIMATE (1 char ≈ 1 credit on eleven_multilingual_v2)")
    print("=" * 94)
    print(f"{'TRACK':<8} {'STATUS':<12} {'AULAS':>6} {'DICAS':>6} {'AULAS (chars)':>14} {'+DICAS (~230/ilha)':>19} {'TOTAL CREDITS':>14}")
    print("-" * 94)
    pending_lesson_chars = 0
    pending_total_chars = 0
    pending_lessons = 0
    pending_hints = 0
    for a in audio_rows:
        st = "JA GRAVADO" if a["recorded"] else "PENDENTE"
        print(f"{a['code']:<8} {st:<12} {a['lessons']:>6} {a['islands']:>6} {a['lesson_chars']:>14,} {a['est_hint_chars']:>19,} {a['total_chars']:>14,}")
        if not a["recorded"]:
            pending_lesson_chars += a["lesson_chars"]
            pending_total_chars += a["total_chars"]
            pending_lessons += a["lessons"]
            pending_hints += a["islands"]
    print("-" * 94)
    print(f"{'PENDENTE':<8} {'10 TRILHAS':<12} {pending_lessons:>6} {pending_hints:>6} {pending_lesson_chars:>14,} {pending_total_chars - pending_lesson_chars:>19,} {pending_total_chars:>14,}")
    print()

    if warnings:
        print(f"WARNINGS ({len(warnings)}):")
        for w in warnings:
            print(f"  ! {w}")
    if errors:
        print(f"ERRORS ({len(errors)}):")
        for e in errors:
            print(f"  X {e}")
        sys.exit(1)
    else:
        print("ALL 12 CERTIFICATION PACKS PASSED 100% OF INTEGRITY CHECKS!")


if __name__ == "__main__":
    main()
