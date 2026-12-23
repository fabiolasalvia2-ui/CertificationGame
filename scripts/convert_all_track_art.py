#!/usr/bin/env python3
"""Convert all 22 newly generated multi-track HD artworks (5 archipelago maps,
8 hero arenas, and 9 solid-black-background boss sprites) into optimized WebP
assets under public/assets/empires/."""

from __future__ import annotations

from collections import deque
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ARTIFACT_DIR = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/26e3a2fd-f561-4e9d-89c8-f10bab9f49b3"
)
OUT_DIR = ROOT / "public" / "assets" / "empires"

MAPS = (
    "archipelago_ccar_f",
    "archipelago_ccar_p",
    "archipelago_ccdv",
    "archipelago_gcp_4",
    "archipelago_gcp_5",
)

ARENAS = (
    "arena_ccar_mcp",
    "arena_ccdv_api",
    "arena_ccdv_prod",
    "arena_cdl_agora",
    "arena_ace_ops",
    "arena_pca_citadel",
    "arena_pde_stream",
    "arena_pcse_fortress",
)

BOSSES = (
    "boss_ccar_f",
    "boss_ccar_p",
    "boss_ccdv_f",
    "boss_ccdv_p",
    "boss_cdl",
    "boss_ace",
    "boss_pca",
    "boss_pde",
    "boss_pcse",
)


def find_latest_artifact(prefix: str) -> Path:
    matches = sorted(ARTIFACT_DIR.glob(f"{prefix}_*.jpg"))
    if not matches:
        raise FileNotFoundError(f"Missing generated artifact matching {prefix}_*.jpg in {ARTIFACT_DIR}")
    return matches[-1]


def remove_black_bg_floodfill(im: Image.Image, thresh: int = 22, feather: int = 26) -> Image.Image:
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
        rgba = rgba.crop((
            max(0, bbox[0] - pad),
            max(0, bbox[1] - pad),
            min(w, bbox[2] + pad),
            min(h, bbox[3] + pad),
        ))
    return rgba


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    total_kb = 0.0

    for key in MAPS:
        im = Image.open(find_latest_artifact(key)).convert("RGB")
        im.thumbnail((1120, 630), Image.Resampling.LANCZOS)
        out = OUT_DIR / f"{key}.webp"
        im.save(out, format="WEBP", quality=78, method=6)
        kb = out.stat().st_size / 1024
        total_kb += kb
        print(f"Map   {out.name:28s}: {kb:6.1f} KB")

    for key in ARENAS:
        im = Image.open(find_latest_artifact(key)).convert("RGB")
        im.thumbnail((1280, 720), Image.Resampling.LANCZOS)
        out = OUT_DIR / f"{key}.webp"
        im.save(out, format="WEBP", quality=76, method=6)
        kb = out.stat().st_size / 1024
        total_kb += kb
        print(f"Arena {out.name:28s}: {kb:6.1f} KB")

    for key in BOSSES:
        im = Image.open(find_latest_artifact(key))
        im.thumbnail((640, 640), Image.Resampling.LANCZOS)
        sprite = remove_black_bg_floodfill(im, thresh=22, feather=26)
        sprite.thumbnail((512, 512), Image.Resampling.LANCZOS)
        out = OUT_DIR / f"{key}.webp"
        sprite.save(out, format="WEBP", quality=80, method=6)
        kb = out.stat().st_size / 1024
        total_kb += kb
        print(f"Boss  {out.name:28s}: {kb:6.1f} KB")

    print(f"\nConverted all {len(MAPS) + len(ARENAS) + len(BOSSES)} new artworks ({total_kb:.1f} KB total)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
