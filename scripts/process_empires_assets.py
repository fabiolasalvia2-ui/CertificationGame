#!/usr/bin/env python3
"""Process Nano Banana generated art into crisp, halo-free WebP game assets.

Outputs 25 optimized WebP assets into public/assets/empires/:
  - 7 isometric territory battle arenas (1152x648)
  - 1 archipelago campaign map (960x540)
  - 1 Mestre Orion painterly portrait (320x320)
  - 4 evolving castle sprites (RGBA, chroma-keyed + despilled)
  - 10 unique boss / siege sprites (RGBA, chroma-keyed + despilled)
  - 2 friendly garrison sprites (ally_paladin, ally_trebuchet, RGBA)

Also writes a visual QA contact sheet to verify clean sprite cutouts.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "assets" / "empires"

# (asset_key, filename_prefix, mode, max_size, crop_border_pct)
# mode: 'arena', 'map', 'portrait', 'key_green', 'key_magenta'
MANIFEST = [
    ("arena_fundamentos", "arena_fundamentos_", "arena", (1152, 648), 0.0),
    ("arena_modelos", "arena_modelos_", "arena", (1152, 648), 0.0),
    ("arena_prompts_workspace", "arena_prompts_", "arena", (1152, 648), 0.0),
    ("arena_rag_embasamento", "arena_rag_", "arena", (1152, 648), 0.0),
    ("arena_agentes", "arena_agentes_", "arena", (1152, 648), 0.0),
    ("arena_cloud_mlops", "arena_cloud_", "arena", (1152, 648), 0.042),
    ("arena_etica_seguranca", "arena_etica_", "arena", (1152, 648), 0.0),
    ("archipelago_map", "archipelago_map_", "map", (960, 540), 0.0),
    ("mestre_orion", "mestre_orion_", "portrait", (320, 320), 0.0),
    ("castle_era1", "castle_era1_", "key_green", (460, 460), 0.0),
    ("castle_era2", "castle_era2_", "key_green", (460, 460), 0.0),
    ("castle_era3", "castle_era3_", "key_green", (460, 460), 0.0),
    ("castle_era4", "castle_era4_", "key_green", (480, 480), 0.0),
    ("boss_q3", "boss_q3_", "key_green", (400, 400), 0.0),
    ("boss_q39", "boss_q39_", "key_green", (400, 400), 0.0),
    ("boss_q11", "boss_q11_", "key_green", (420, 420), 0.0),
    ("boss_q5", "boss_q5_", "key_green", (400, 400), 0.0),
    ("boss_q78", "boss_q78_", "key_green", (400, 400), 0.0),
    ("boss_q10", "boss_q10_", "key_magenta", (400, 400), 0.0),
    ("boss_q7", "boss_q7_", "key_magenta", (400, 400), 0.0),
    ("boss_q4", "boss_q4_", "key_green", (420, 420), 0.0),
    ("boss_q9", "boss_q9_", "key_green", (420, 420), 0.0),
    ("boss_q1", "boss_q1_", "key_magenta", (400, 400), 0.0),
    ("ally_paladin", "ally_paladin_", "key_green", (300, 300), 0.0),
    ("ally_trebuchet", "ally_trebuchet_", "key_green", (300, 300), 0.0),
]


def find_source(src_dir: Path, prefix: str) -> Path:
    matches = sorted(src_dir.glob(f"{prefix}*"))
    if not matches:
        raise FileNotFoundError(f"No source file starting with {prefix!r} in {src_dir}")
    return matches[-1]


def chroma_key(img: Image.Image, key_type: str) -> Image.Image:
    """Soft chroma-key removal + edge despill for #00FF00 green or #FF00FF magenta."""
    rgba = img.convert("RGBA")
    w, h = rgba.size
    pixels = rgba.load()

    # Pass 1: Compute continuous spill/key score for every pixel
    for y in range(h):
        for x in range(w):
            r, g, b, a = pixels[x, y]
            if key_type == "key_green":
                # Excess green over max(R, B)
                rb_max = r if r > b else b
                excess = g - rb_max
                # Strong pure neon green background has high g and high excess
                if g > 130 and excess > 48:
                    # Smooth ramp: excess >= 92 -> alpha 0; 48..92 -> smooth transition
                    if excess >= 92:
                        na = 0
                    else:
                        t = (excess - 48) / 44.0
                        na = int(round(255 * (1.0 - t)))
                    # Despill green channel cleanly on semi-transparent fringe
                    ng = rb_max if g > rb_max else g
                    pixels[x, y] = (r, ng, b, na)
                elif g > 90 and excess > 22:
                    # Mild edge spill suppression without cutting alpha
                    ng = int(rb_max + (g - rb_max) * 0.25)
                    pixels[x, y] = (r, ng, b, a)
            else:
                # key_magenta: excess of min(R, B) over G
                rb_min = r if r < b else b
                excess = rb_min - g
                if rb_min > 125 and excess > 48:
                    if excess >= 92:
                        na = 0
                    else:
                        t = (excess - 48) / 44.0
                        na = int(round(255 * (1.0 - t)))
                    # Despill magenta fringe (pull R & B toward neutral/G)
                    cap = g + 14
                    nr = cap if r > cap else r
                    nb = cap if b > cap else b
                    pixels[x, y] = (nr, g, nb, na)
                elif rb_min > 90 and excess > 24:
                    cap = int(g + (rb_min - g) * 0.25)
                    nr = cap if r > cap else r
                    nb = cap if b > cap else b
                    pixels[x, y] = (nr, g, nb, a)

    # Pass 2: Light 1-pixel alpha edge defringe (removes any 1px bright anti-alias rim)
    alpha = rgba.getchannel("A")
    # Shrink alpha very subtly at extreme fringe via MinFilter blended with original
    eroded = alpha.filter(ImageFilter.MinFilter(3))
    r_ch, g_ch, b_ch, _ = rgba.split()
    a_px = alpha.load()
    e_px = eroded.load()
    r_px = r_ch.load()
    g_px = g_ch.load()
    b_px = b_ch.load()
    for y in range(h):
        for x in range(w):
            av = a_px[x, y]
            ev = e_px[x, y]
            if av > 0 and ev == 0:
                # Outer 1-px silhouette pixel: soften alpha & clamp any residual key color
                a_px[x, y] = int(av * 0.55)
                if key_type == "key_green":
                    rb = max(r_px[x, y], b_px[x, y])
                    if g_px[x, y] > rb:
                        g_px[x, y] = rb
                else:
                    gv = g_px[x, y]
                    if r_px[x, y] > gv + 12 and b_px[x, y] > gv + 12:
                        r_px[x, y] = min(r_px[x, y], gv + 12)
                        b_px[x, y] = min(b_px[x, y], gv + 12)

    out = Image.merge("RGBA", (r_ch, g_ch, b_ch, alpha))

    # Auto-crop transparent padding while keeping 6px clean breathing room
    bbox = out.getchannel("A").point(lambda p: 255 if p > 18 else 0).getbbox()
    if bbox:
        pad = 6
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(w, bbox[2] + pad)
        y1 = min(h, bbox[3] + pad)
        out = out.crop((x0, y0, x1, y1))

    return out


def process_all(src_dir: Path, qa_out: Path | None) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sprites_for_qa: list[tuple[str, Image.Image]] = []
    total_bytes = 0

    for key, prefix, mode, target_size, crop_pct in MANIFEST:
        src_path = find_source(src_dir, prefix)
        img = Image.open(src_path)

        if crop_pct > 0:
            w, h = img.size
            dx = int(w * crop_pct)
            dy = int(h * crop_pct)
            img = img.crop((dx, dy, w - dx, h - dy))

        out_path = OUT_DIR / f"{key}.webp"

        if mode in ("arena", "map", "portrait"):
            img = img.convert("RGB").resize(target_size, Image.Resampling.LANCZOS)
            q = 82 if mode == "arena" else 85
            img.save(out_path, "WEBP", quality=q, method=6)
        else:
            cut = chroma_key(img, mode)
            cut.thumbnail(target_size, Image.Resampling.LANCZOS)
            cut.save(out_path, "WEBP", quality=88, alpha_quality=92, method=6)
            sprites_for_qa.append((key, cut))

        sz = out_path.stat().st_size
        total_bytes += sz
        print(f"  {key:<24} -> {out_path.name:<28} ({sz / 1024:6.1f} KB)")

    print(f"\nTotal processed assets: {len(MANIFEST)} files, {total_bytes / 1024:.1f} KB ({total_bytes / (1024 * 1024):.2f} MB)")

    if qa_out and sprites_for_qa:
        cols = 4
        rows = (len(sprites_for_qa) + cols - 1) // cols
        cell = 260
        sheet = Image.new("RGB", (cols * cell, rows * cell), (28, 36, 48))
        # Subtle checker backdrop so any green/magenta fringe jumps out immediately
        for idx, (key, spr) in enumerate(sprites_for_qa):
            r, c = divmod(idx, cols)
            x0, y0 = c * cell, r * cell
            bg = Image.new("RGB", (cell, cell), (36, 44, 34) if (r + c) % 2 == 0 else (44, 36, 48))
            thumb = spr.copy()
            thumb.thumbnail((cell - 20, cell - 20), Image.Resampling.LANCZOS)
            ox = (cell - thumb.width) // 2
            oy = (cell - thumb.height) // 2
            bg.paste(thumb, (ox, oy), thumb)
            sheet.paste(bg, (x0, y0))
        qa_out.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(qa_out, "PNG")
        print(f"Saved sprite cutout QA sheet -> {qa_out}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Process Nano Banana images into GAIL Empires WebP assets.")
    parser.add_argument("--src", type=Path, required=True, help="Directory with raw generated images.")
    parser.add_argument("--qa", type=Path, default=None, help="Optional PNG path for cutout QA contact sheet.")
    args = parser.parse_args()
    process_all(args.src, args.qa)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
