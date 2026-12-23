#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/pmle-pack.json
AND convert generated PMLE HD artworks into optimized WebP assets in
public/assets/empires/.
"""

from __future__ import annotations

import json
import sys
from collections import Counter, deque
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from lessons_data import BOSS_ROSTER, BRIEFINGS, OFFICIAL_SECTIONS, TERRITORIES
from questions_d1_d2 import QUESTIONS_D1_D2
from questions_d3_d4 import QUESTIONS_D3_D4
from questions_d5_d6 import QUESTIONS_D5_D6

ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/26e3a2fd-f561-4e9d-89c8-f10bab9f49b3"
)
EMPIRES_ART_DIR = ROOT / "public" / "assets" / "empires"
OUT_PACK = ROOT / "content" / "packs" / "pmle-pack.json"

# Align the 6 minimap pin coordinates dead-center on the 6 painted islands of archipelago_pmle
MINIMAP_COORDS = {
    "pmle_lowcode": (0.18, 0.28),
    "pmle_dados":   (0.50, 0.28),
    "pmle_treino":  (0.82, 0.26),
    "pmle_serving": (0.18, 0.72),
    "pmle_mlops":   (0.50, 0.72),
    "pmle_monitor": (0.81, 0.68),
}


def find_latest_artifact(prefix: str) -> Path:
    matches = sorted(ARTIFACT_DIR.glob(f"{prefix}_*.jpg"))
    if not matches:
        raise FileNotFoundError(f"No generated artifact matching {prefix}_*.jpg in {ARTIFACT_DIR}")
    return matches[-1]


def remove_black_bg_floodfill(im: Image.Image, thresh: int = 24, feather: int = 24) -> Image.Image:
    """Cleanly key out solid black border pixels on boss sprites via edge flood-fill
    with soft anti-aliased feathering so internal dark armor details stay 100% opaque."""
    rgba = im.convert("RGBA")
    w, h = rgba.size
    px = rgba.load()
    visited = [[False] * w for _ in range(h)]
    q: deque[tuple[int, int]] = deque()

    def is_bg(r: int, g: int, b: int) -> bool:
        return max(r, g, b) <= thresh

    for x in range(w):
        for y in (0, h - 1):
            r, g, b, _ = px[x, y]
            if is_bg(r, g, b) and not visited[y][x]:
                visited[y][x] = True
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            r, g, b, _ = px[x, y]
            if is_bg(r, g, b) and not visited[y][x]:
                visited[y][x] = True
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        px[cx, cy] = (0, 0, 0, 0)
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                r, g, b, _ = px[nx, ny]
                if is_bg(r, g, b):
                    visited[ny][nx] = True
                    q.append((nx, ny))

    # Soft 1px-2px anti-alias feather on pixels bordering transparent background
    border_soft: list[tuple[int, int, int, int, int, int]] = []
    for y in range(1, h - 1):
        for x in range(1, w - 1):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            lum = max(r, g, b)
            if lum < thresh + feather:
                if (
                    px[x - 1, y][3] == 0
                    or px[x + 1, y][3] == 0
                    or px[x, y - 1][3] == 0
                    or px[x, y + 1][3] == 0
                ):
                    new_a = max(0, min(255, int(255 * (lum - thresh) / max(1, feather))))
                    border_soft.append((x, y, r, g, b, new_a))
    for x, y, r, g, b, na in border_soft:
        px[x, y] = (r, g, b, na)

    bbox = rgba.getbbox()
    if bbox:
        pad = 12
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(w, bbox[2] + pad)
        y1 = min(h, bbox[3] + pad)
        rgba = rgba.crop((x0, y0, x1, y1))
    return rgba


def convert_art_assets() -> None:
    EMPIRES_ART_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Archipelago map (minimap + background)
    map_src = find_latest_artifact("archipelago_pmle")
    im = Image.open(map_src).convert("RGB")
    im.thumbnail((1120, 630), Image.Resampling.LANCZOS)
    out = EMPIRES_ART_DIR / "archipelago_pmle.webp"
    im.save(out, format="WEBP", quality=80, method=6)
    print(f"Saved {out.name}: {out.stat().st_size / 1024:.1f} KB")

    # 2. 6 Bespoke PMLE Arenas
    for arena_key in (
        "arena_pmle_lowcode",
        "arena_pmle_dados",
        "arena_pmle_treino",
        "arena_pmle_serving",
        "arena_pmle_mlops",
        "arena_pmle_monitor",
    ):
        src = find_latest_artifact(arena_key)
        im = Image.open(src).convert("RGB")
        im.thumbnail((1280, 720), Image.Resampling.LANCZOS)
        out = EMPIRES_ART_DIR / f"{arena_key}.webp"
        im.save(out, format="WEBP", quality=78, method=6)
        print(f"Saved {out.name}: {out.stat().st_size / 1024:.1f} KB")

    # 3. 6 Bespoke PMLE Bosses (transparent background RGBA WebP)
    for boss_key in (
        "boss_pmle_d1",
        "boss_pmle_d2",
        "boss_pmle_d3",
        "boss_pmle_d4",
        "boss_pmle_d5",
        "boss_pmle_d6",
    ):
        src = find_latest_artifact(boss_key)
        im = Image.open(src)
        im.thumbnail((640, 640), Image.Resampling.LANCZOS)
        sprite = remove_black_bg_floodfill(im, thresh=22, feather=26)
        sprite.thumbnail((512, 512), Image.Resampling.LANCZOS)
        out = EMPIRES_ART_DIR / f"{boss_key}.webp"
        sprite.save(out, format="WEBP", quality=82, method=6)
        print(f"Saved {out.name}: {out.stat().st_size / 1024:.1f} KB")


def validate_and_write_pack() -> None:
    territories = []
    for t in TERRITORIES:
        tc = dict(t)
        mx, my = MINIMAP_COORDS[t["id"]]
        tc["mx"] = mx
        tc["my"] = my
        for coord_k in ("cx", "cy", "ex", "ey"):
            assert isinstance(tc.get(coord_k), (int, float)), f"Missing numeric {coord_k} on territory {tc['id']}"
        territories.append(tc)

    for sec in OFFICIAL_SECTIONS:
        assert sec.get("categoryIds"), f"Missing categoryIds on section {sec['sectionNumber']}"
        assert sec.get("accentHex") and sec.get("summary"), f"Missing accentHex/summary on section {sec['sectionNumber']}"

    questions = [*QUESTIONS_D1_D2, *QUESTIONS_D3_D4, *QUESTIONS_D5_D6]
    terr_ids = {t["id"] for t in territories}
    boss_keys = {b["bossKey"] for b in BOSS_ROSTER}
    lesson_audio_ids = {
        les["audioId"]
        for br in BRIEFINGS.values()
        for les in br["lessons"]
    }
    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    multi_count = 0
    code_q_count = 0
    code_lesson_count = sum(
        1
        for br in BRIEFINGS.values()
        for les in br["lessons"]
        if les.get("codeSnippet")
    )

    for q in questions:
        qid = q["id"]
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)
        assert q["terr"] in terr_ids, f"Unknown territory {q['terr']} on {qid}"
        assert q["bossKey"] in boss_keys, f"Unknown bossKey {q['bossKey']} on {qid}"
        assert q["audioId"] in lesson_audio_ids, f"Unknown audioId {q['audioId']} on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic"), f"Missing hint/exp/relic on {qid}"
        if q.get("codeSnippet"):
            assert q.get("codeLang"), f"Missing codeLang for codeSnippet on {qid}"
            code_q_count += 1
        req = q.get("requiredSelections", 1)
        opts = q.get("opts", [])
        ok_opts = [o for o in opts if o.get("ok")]
        assert len(ok_opts) == req, f"{qid}: requiredSelections={req} but ok_opts={len(ok_opts)}"
        if req > 1:
            multi_count += 1
        for o in opts:
            assert o.get("t") and o.get("tPt"), f"{qid} opt {o.get('id')} missing EN/PT text"
            if not o.get("ok"):
                assert o.get("why"), f"{qid} wrong opt {o.get('id')} missing Portuguese 'why'"
        sec_counts[q["sectionNumber"]] += 1

    # Verify all 6 official sections sum to 100% weight & all 18 lessons present
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    lesson_total = sum(len(BRIEFINGS[t["id"]]["lessons"]) for t in territories)
    assert lesson_total == 18, f"Expected 18 official lessons, found {lesson_total}"
    assert len(questions) == 84, f"Expected 84 PMLE questions, found {len(questions)}"

    quotas = [
        {"sec": 1, "n": 8},
        {"sec": 2, "n": 9},
        {"sec": 3, "n": 13},
        {"sec": 4, "n": 12},
        {"sec": 5, "n": 11},
        {"sec": 6, "n": 7},
    ]
    assert sum(q["n"] for q in quotas) == 60, "Simulado quotas must sum to 60"
    for item in quotas:
        assert sec_counts[item["sec"]] >= item["n"], f"Section {item['sec']} has fewer questions than quota!"

    pack = {
        "packId": "pmle-en-pt",
        "certId": "pmle",
        "certCode": "PMLE",
        "certName": "Professional Machine Learning Engineer",
        "shortName": "IMPÉRIO PMLE · ML ENGINEER",
        "provider": "google_cloud",
        "providerLabel": "Google Cloud",
        "accentHex": "#EC4899",
        "mapArtKey": "archipelago_pmle",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT + 💻 Código SQL/Python",
        "examVersion": "Jun/2026",
        "updatedAt": "2026-12-23",
        "examGuideSource": "Google Cloud Professional Machine Learning Engineer Exam Guide (June 2026 · 6 Sections · Gemini Enterprise Agent Platform & Vertex AI)",
        "passingScore1000": 700,
        "simuladoConfig": {
            "total": 60,
            "durationMin": 120,
            "weightsLabel": "13/16/21/20/18/13%",
            "quotas": quotas,
        },
        "ages": [
            {"id": 1, "name": "Era I · Forja SQL & Features", "minRatio": 0, "badge": "Laboratório BigQuery ML"},
            {"id": 2, "name": "Era II · Escala de Tensores", "minRatio": 0.22, "badge": "Núcleo GPU & TPU"},
            {"id": 3, "name": "Era III · Fortaleza de Serving", "minRatio": 0.50, "badge": "Cidadela MLOps & Pipelines"},
            {"id": 4, "name": "Era IV · Mestre PMLE Google Cloud", "minRatio": 0.78, "badge": "Maravilha Agent Platform"},
        ],
        "resMeta": [
            {"key": "ethics", "icon": "🛡️", "name": "Model Armor", "col": "#fb7185"},
            {"key": "finops", "icon": "💰", "name": "FinOps GPU", "col": "#f59e0b"},
            {"key": "velocity", "icon": "⚡", "name": "MLOps & Escala", "col": "#38bdf8"},
            {"key": "accuracy", "icon": "🎯", "name": "Precisão ML", "col": "#a855f7"},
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
        f"  Questions: {len(questions)} ({multi_count} multi-select, {code_q_count} with SQL/Python/YAML code)\n"
        f"  By Section: {dict(sorted(sec_counts.items()))}\n"
        f"  Lessons: {lesson_total} ({code_lesson_count} with code snippets)\n"
        f"  Territories: {len(territories)} | Bosses: {len(BOSS_ROSTER)}"
    )


def main() -> int:
    convert_art_assets()
    validate_and_write_pack()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
