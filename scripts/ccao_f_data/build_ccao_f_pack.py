#!/usr/bin/env python3
"""Compile, strictly validate, and package content/packs/ccao_f-pack.json
AND convert generated CCAO-F HD artworks into optimized WebP assets in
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
OUT_PACK = ROOT / "content" / "packs" / "ccao_f-pack.json"

# Align the 6 minimap pin coordinates dead-center on the 6 painted islands of archipelago_ccao
MINIMAP_COORDS = {
    "ccao_prompts":    (0.18, 0.30),
    "ccao_qualidade":  (0.52, 0.24),
    "ccao_modelos":    (0.83, 0.30),
    "ccao_fluxos":     (0.18, 0.72),
    "ccao_projetos":   (0.50, 0.66),
    "ccao_governanca": (0.84, 0.72),
}


def find_latest_artifact(prefix: str) -> Path:
    matches = sorted(ARTIFACT_DIR.glob(f"{prefix}_*.jpg"))
    if not matches:
        raise FileNotFoundError(f"No generated artifact matching {prefix}_*.jpg in {ARTIFACT_DIR}")
    return matches[-1]


def remove_black_bg_floodfill(im: Image.Image, thresh: int = 24, feather: int = 22) -> Image.Image:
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
    map_src = find_latest_artifact("archipelago_ccao")
    im = Image.open(map_src).convert("RGB")
    im.thumbnail((1120, 630), Image.Resampling.LANCZOS)
    out = EMPIRES_ART_DIR / "archipelago_ccao.webp"
    im.save(out, format="WEBP", quality=80, method=6)
    print(f"Saved {out.name}: {out.stat().st_size / 1024:.1f} KB")

    # 2. 6 Bespoke CCAO-F Arenas
    for arena_key in (
        "arena_ccao_prompts",
        "arena_ccao_qualidade",
        "arena_ccao_modelos",
        "arena_ccao_fluxos",
        "arena_ccao_projetos",
        "arena_ccao_governanca",
    ):
        src = find_latest_artifact(arena_key)
        im = Image.open(src).convert("RGB")
        im.thumbnail((1280, 720), Image.Resampling.LANCZOS)
        out = EMPIRES_ART_DIR / f"{arena_key}.webp"
        im.save(out, format="WEBP", quality=78, method=6)
        print(f"Saved {out.name}: {out.stat().st_size / 1024:.1f} KB")

    # 3. 6 Bespoke CCAO-F Bosses (transparent background RGBA WebP)
    for boss_key in (
        "boss_ccao_d1",
        "boss_ccao_d2",
        "boss_ccao_d3",
        "boss_ccao_d4",
        "boss_ccao_d5",
        "boss_ccao_d6",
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
        territories.append(tc)

    questions = [*QUESTIONS_D1_D2, *QUESTIONS_D3_D4, *QUESTIONS_D5_D6]
    terr_ids = {t["id"] for t in territories}
    boss_keys = {b["bossKey"] for b in BOSS_ROSTER}
    seen_ids: set[str] = set()
    sec_counts: Counter[int] = Counter()
    multi_count = 0

    for q in questions:
        qid = q["id"]
        assert qid not in seen_ids, f"Duplicate question id: {qid}"
        seen_ids.add(qid)
        assert q["terr"] in terr_ids, f"Unknown territory {q['terr']} on {qid}"
        assert q["bossKey"] in boss_keys, f"Unknown bossKey {q['bossKey']} on {qid}"
        assert q.get("prompt") and q.get("promptPt"), f"Missing EN/PT prompt on {qid}"
        assert q.get("hint") and q.get("exp") and q.get("relic"), f"Missing hint/exp/relic on {qid}"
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

    # Verify all 6 domains sum to 100% weight & all 21 lessons present
    weight_sum = sum(s["weightPercent"] for s in OFFICIAL_SECTIONS)
    assert weight_sum == 100, f"Weights sum to {weight_sum}, expected 100"
    lesson_total = sum(len(BRIEFINGS[t["id"]]["lessons"]) for t in territories)
    assert lesson_total == 21, f"Expected 21 official lessons, found {lesson_total}"

    pack = {
        "packId": "ccao-f-en-pt",
        "certId": "ccao_f",
        "certCode": "CCAO-F",
        "certName": "Claude Certified Associate – Foundations",
        "shortName": "REINO CLAUDE · CCAO-F",
        "provider": "anthropic",
        "providerLabel": "Anthropic",
        "accentHex": "#D97757",
        "mapArtKey": "archipelago_ccao",
        "bilingual": True,
        "examLanguageLabel": "🇺🇸 Questões em Inglês (Prova Real) + 🌐 Tradução PT em 1 clique · Aulas 100% PT",
        "examVersion": "1.1 (Dez/2026)",
        "updatedAt": "2026-12-22",
        "examGuideSource": "Anthropic Claude Certified Associate - Foundations Exam Guide v1.1 (Effective December 7, 2026 · 6 Domains · 21 Official Skills)",
        "passingScore1000": 720,
        "simuladoConfig": {
            "total": 70,
            "durationMin": 120,
            "weightsLabel": "15/20/15/18/15/17%",
            "quotas": [
                {"sec": 1, "n": 11},
                {"sec": 2, "n": 14},
                {"sec": 3, "n": 11},
                {"sec": 4, "n": 12},
                {"sec": 5, "n": 10},
                {"sec": 6, "n": 12},
            ],
        },
        "ages": [
            {"id": 1, "name": "Era I · Clareza de Prompts", "minRatio": 0, "badge": "Oficina de Terracota"},
            {"id": 2, "name": "Era II · Tribunal da Verificação", "minRatio": 0.2, "badge": "Cidadela do Discernimento"},
            {"id": 3, "name": "Era III · Fluxos & Projects", "minRatio": 0.48, "badge": "Biblioteca & Aquedutos"},
            {"id": 4, "name": "Era IV · Mestre Fluente 4D", "minRatio": 0.76, "badge": "Maravilha Anthropic"},
        ],
        "resMeta": [
            {"key": "ethics", "icon": "🛡️", "name": "Diligência", "col": "#14b8a6"},
            {"key": "finops", "icon": "✍️", "name": "Descrição", "col": "#f59e0b"},
            {"key": "velocity", "icon": "⚡", "name": "Delegação", "col": "#fb923c"},
            {"key": "accuracy", "icon": "⚖️", "name": "Discernimento", "col": "#34d399"},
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
        f"SUCCESS! Wrote {OUT_PACK} ({OUT_PACK.stat().st_size / 1024:.1f} KB): "
        f"{len(questions)} bilingual EN/PT questions ({multi_count} multi-select), "
        f"6 domains ({dict(sorted(sec_counts.items()))}), {lesson_total} didactic PT lessons!"
    )


if __name__ == "__main__":
    convert_art_assets()
    validate_and_write_pack()
