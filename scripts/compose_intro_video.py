#!/usr/bin/env python3
"""
Jogo da Certificação — Compositor Híbrido de Abertura (Opções 3 + 4 + 5)

Gera `artifacts/video/intro.mp4` (1280x720, 30fps, H.264 faststart):
  - Base sempre ativa (Opção 3): Motion Graphics 100% animado em português
    (partículas douradas, portais rotativos, medalhões das 5 classes de Mestres,
    batalha tática animada, portais Google Cloud & Anthropic e finalização
    JOGO DA CERTIFICAÇÃO — zero slides de imagens estáticas!).
  - Suporte plug-and-play automático para Opção 4 (Veo 3 / Flow):
    Se existirem arquivos em `media_inputs/`:
      - `media_inputs/veo_transform.mp4` (entra no Ato 2 sob moldura/títulos animados)
      - `media_inputs/veo_battle.mp4`    (entra no Ato 3 sob HUD/efeitos de batalha)
      - `media_inputs/veo_realms.mp4`    (entra no Ato 4 sob portais/placar)
  - Suporte plug-and-play automático para Opção 5 (Apresentador / Mestre em PT-BR):
      - `media_inputs/apresentador.mp4`  (encaixado automaticamente como estúdio
        Picture-in-Picture com moldura dourada + legenda de nome + ducking da trilha!)

Uso:
  python3 scripts/compose_intro_video.py
"""
from __future__ import annotations

import math
import os
import random
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT_MP4 = ROOT / "artifacts" / "video" / "intro.mp4"
BGM_MP3 = ROOT / "public" / "audio" / "bgm" / "bgm_campanha.mp3"
AVATARS_DIR = ROOT / "public" / "assets" / "empires"
MEDIA_INPUTS = ROOT / "media_inputs"

W, H = 1280, 720
FPS = 30
DURATION = 24.0
TOTAL_FRAMES = int(DURATION * FPS)

FONT_BOLD_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_SERIF_CANDIDATES = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_REG_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]


def load_font(candidates: List[str], size: int) -> ImageFont.FreeTypeFont:
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if v < lo else (hi if v > hi else v)


def ease_out_cubic(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def ease_out_back(t: float) -> float:
    t = clamp(t)
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((t - 1.0) ** 3) + c1 * ((t - 1.0) ** 2)


def make_radial_glow(radius: int, color: Tuple[int, int, int], alpha_max: int) -> Image.Image:
    size = radius * 2
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    steps = 26
    for i in range(steps, 0, -1):
        r = int(radius * (i / steps))
        frac = 1.0 - (i / steps)
        a = int(alpha_max * (frac ** 1.85))
        draw.ellipse((radius - r, radius - r, radius + r, radius + r), fill=(*color, a))
    return img


def make_base_backdrop() -> Image.Image:
    """Rich deep sapphire-obsidian radial gradient with subtle vignette."""
    img = Image.new("RGBA", (W, H), (7, 11, 20, 255))
    glow_blue = make_radial_glow(440, (24, 92, 168), 85)
    glow_gold = make_radial_glow(380, (198, 134, 34), 68)
    glow_amber = make_radial_glow(360, (194, 86, 42), 54)
    img.alpha_composite(glow_blue, (W // 4 - 440, H // 2 - 440))
    img.alpha_composite(glow_gold, (W // 2 - 380, H // 2 - 420))
    img.alpha_composite(glow_amber, (3 * W // 4 - 360, H // 2 - 340))
    return img


def make_circular_medallion(path: Path, diameter: int, border_col: Tuple[int, int, int]) -> Image.Image:
    out = Image.new("RGBA", (diameter + 16, diameter + 16), (0, 0, 0, 0))
    if path.exists():
        src = Image.open(path).convert("RGBA").resize((diameter, diameter), Image.Resampling.LANCZOS)
    else:
        src = Image.new("RGBA", (diameter, diameter), (36, 28, 18, 255))
    mask = Image.new("L", (diameter, diameter), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, diameter - 1, diameter - 1), fill=255)
    circ = Image.new("RGBA", (diameter, diameter), (0, 0, 0, 0))
    circ.paste(src, (0, 0), mask)
    draw = ImageDraw.Draw(out)
    cx, cy = (diameter + 16) // 2, (diameter + 16) // 2
    r = diameter // 2
    draw.ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), outline=(*border_col, 140), width=3)
    draw.ellipse((cx - r - 2, cy - r - 2, cx + r + 2, cy + r + 2), outline=(254, 243, 199, 245), width=3)
    out.alpha_composite(circ, (8, 8))
    return out


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    cx: float,
    y: float,
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int, int],
    shadow: Tuple[int, int, int, int] = (4, 6, 12, 220),
    shadow_offset: int = 3,
) -> Tuple[int, int]:
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = cx - tw / 2.0
    if shadow[3] > 0:
        draw.text((x + shadow_offset, y + shadow_offset), text, font=font, fill=shadow)
    draw.text((x, y), text, font=font, fill=fill)
    return tw, th


def draw_pill(
    draw: ImageDraw.ImageDraw,
    text: str,
    cx: float,
    cy: float,
    font: ImageFont.FreeTypeFont,
    bg: Tuple[int, int, int, int],
    border: Tuple[int, int, int, int],
    fg: Tuple[int, int, int, int],
    pad_x: int = 20,
    pad_y: int = 8,
) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x0 = cx - tw / 2.0 - pad_x
    y0 = cy - th / 2.0 - pad_y
    x1 = cx + tw / 2.0 + pad_x
    y1 = cy + th / 2.0 + pad_y
    draw.rounded_rectangle((x0, y0, x1, y1), radius=20, fill=bg, outline=border, width=2)
    draw.text((cx - tw / 2.0, cy - th / 2.0 - 2), text, font=font, fill=fg)


def draw_rotating_portal(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    radius: float,
    t: float,
    primary: Tuple[int, int, int],
    secondary: Tuple[int, int, int],
    alpha: float = 1.0,
) -> None:
    a1 = int(235 * alpha)
    a2 = int(175 * alpha)
    a3 = int(120 * alpha)
    # Outer rotating arcs
    for k in range(6):
        ang0 = (t * 42 + k * 60) % 360
        draw.arc(
            (cx - radius, cy - radius, cx + radius, cy + radius),
            start=ang0,
            end=ang0 + 36,
            fill=(*primary, a1),
            width=4,
        )
    # Counter-rotating inner rune ring
    r2 = radius * 0.80
    for k in range(10):
        ang0 = (-t * 68 + k * 36) % 360
        draw.arc(
            (cx - r2, cy - r2, cx + r2, cy + r2),
            start=ang0,
            end=ang0 + 20,
            fill=(*secondary, a2),
            width=3,
        )
    # Orbiting energy sparks
    r3 = radius * 0.92
    for k in range(8):
        rad = math.radians(t * 58 + k * 45)
        px = cx + math.cos(rad) * r3
        py = cy + math.sin(rad) * r3
        pr = 4.5 + 1.8 * math.sin(t * 5 + k)
        draw.ellipse((px - pr, py - pr, px + pr, py + pr), fill=(255, 250, 225, a1))
    # Subtle inner ring
    r4 = radius * 0.58
    draw.ellipse((cx - r4, cy - r4, cx + r4, cy + r4), outline=(*primary, a3), width=2)


def render_pure_motion_graphics(out_video_only: Path) -> None:
    """Renders 24s 1280x720 30fps pure Motion Graphics directly into FFmpeg pipe."""
    base_bg = make_base_backdrop()
    glow_gold_sm = make_radial_glow(130, (251, 191, 36), 125)
    glow_gold_lg = make_radial_glow(280, (245, 180, 52), 130)
    glow_cyan_lg = make_radial_glow(240, (56, 189, 248), 115)
    glow_terra_lg = make_radial_glow(240, (234, 118, 72), 115)
    glow_purple_md = make_radial_glow(180, (192, 132, 252), 110)

    # Load 5 Master class medallions (circular tokens — NOT static fullscreen photos!)
    master_specs = [
        ("Arquiteta Quântica", "avatar_arquiteta.webp", (56, 189, 248)),
        ("Mago de Prompts", "avatar_mago.webp", (192, 132, 252)),
        ("Guardiã da Ética", "avatar_guardia.webp", (52, 211, 153)),
        ("Eng. de Agentes", "avatar_engenheiro.webp", (251, 191, 36)),
        ("Estrategista", "avatar_estrategista.webp", (249, 115, 22)),
    ]
    medallions = [
        (name, col, make_circular_medallion(AVATARS_DIR / fn, 112, col))
        for name, fn, col in master_specs
    ]
    castle_medallions = [
        make_circular_medallion(AVATARS_DIR / f"castle_era{k}.webp", 186, (56, 189, 248) if k < 3 else (251, 191, 36))
        for k in range(1, 5)
    ]
    boss_medallion = make_circular_medallion(AVATARS_DIR / "boss_q5.webp", 186, (244, 114, 182))

    # Hoisted fonts (loaded once for crisp 30fps speed)
    f_pill = load_font(FONT_BOLD_CANDIDATES, 18)
    f_small = load_font(FONT_BOLD_CANDIDATES, 19)
    f_med = load_font(FONT_BOLD_CANDIDATES, 25)
    f_portal_lbl = load_font(FONT_BOLD_CANDIDATES, 22)
    f_sub = load_font(FONT_REG_CANDIDATES, 23)
    f_h44 = load_font(FONT_BOLD_CANDIDATES, 44)
    f_h40 = load_font(FONT_BOLD_CANDIDATES, 40)
    f_h42 = load_font(FONT_BOLD_CANDIDATES, 42)
    f_big = load_font(FONT_BOLD_CANDIDATES, 60)
    f_serif62 = load_font(FONT_SERIF_CANDIDATES, 62)
    f_hero = load_font(FONT_SERIF_CANDIDATES, 70)
    f_chip = load_font(FONT_BOLD_CANDIDATES, 17)

    # Deterministic starfield & golden embers & constellation nodes
    rng = random.Random(202612)
    embers = [
        (rng.uniform(0, W), rng.uniform(0, H), rng.uniform(18, 68), rng.uniform(1.6, 4.4), rng.uniform(0, 6.28), rng.choice([(253, 224, 71), (125, 211, 252), (253, 186, 116)]))
        for _ in range(72)
    ]
    nodes = [
        (rng.uniform(60, W - 60), rng.uniform(60, H - 60), rng.uniform(-16, 16), rng.uniform(-12, 12))
        for _ in range(22)
    ]
    doc_cards = [
        (rng.uniform(120, W - 120), rng.uniform(110, H - 110), rng.uniform(0, 6.28), rng.choice(["PDF · 420 pág.", "SLIDES · 180", "APOSTILA IA", "GUIA EXAME", "QUESTÕES", "RESUMO 2026"]))
        for _ in range(10)
    ]

    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "20",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(out_video_only),
    ]
    proc = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    try:
        for frame_idx in range(TOTAL_FRAMES):
            t = frame_idx / FPS
            frame = base_bg.copy()
            draw = ImageDraw.Draw(frame, "RGBA")

            # 1. Subtle drifting neural constellation mesh
            pts = []
            for x0, y0, vx, vy in nodes:
                px = (x0 + vx * t) % W
                py = (y0 + vy * t) % H
                pts.append((px, py))
            for i in range(len(pts)):
                x1, y1 = pts[i]
                for j in range(i + 1, len(pts)):
                    x2, y2 = pts[j]
                    dist2 = (x1 - x2) ** 2 + (y1 - y2) ** 2
                    if dist2 < 210 * 210:
                        a = int(38 * (1.0 - math.sqrt(dist2) / 210.0))
                        draw.line((x1, y1, x2, y2), fill=(125, 211, 252, a), width=1)
                draw.ellipse((x1 - 2.5, y1 - 2.5, x1 + 2.5, y1 + 2.5), fill=(253, 224, 71, 80))

            # 2. Rising golden/sapphire bokeh embers
            for ex, ey, spd, rad, ph, col in embers:
                x = (ex + math.sin(t * 1.1 + ph) * 28.0) % W
                y = (ey - spd * t) % H
                twinkle = 0.55 + 0.45 * math.sin(t * 3.5 + ph)
                a = int(175 * twinkle)
                draw.ellipse((x - rad, y - rad, x + rad, y + rad), fill=(*col, a))

            # 3. Subtle cinematic top/bottom golden accent hairlines
            draw.line((48, 36, W - 48, 36), fill=(217, 174, 86, 65), width=1)
            draw.line((48, H - 36, W - 48, H - 36), fill=(217, 174, 86, 65), width=1)

            # ==============================================================
            # ACT 1 (0.0 – 4.5s): ESTUDE JOGANDO · DOMINE A PROVA
            # ==============================================================
            if t < 4.5:
                fade_in = ease_out_cubic(t / 0.65)
                fade_out = 1.0 - ease_out_cubic((t - 3.95) / 0.55)
                act_a = clamp(fade_in * fade_out)

                pull = ease_out_cubic(clamp((t - 0.8) / 3.2))
                frame.alpha_composite(glow_gold_lg, (W // 2 - 280, H // 2 - 280))
                draw_rotating_portal(draw, W / 2, H / 2, 130 + 95 * pull, t, (251, 191, 36), (56, 189, 248), alpha=0.55 * act_a)

                for cx0, cy0, ph, label in doc_cards:
                    ang = ph + pull * 2.4
                    ox = cx0 + (W / 2 - cx0) * (pull * 0.78) + math.cos(ang) * (40 * (1.0 - pull))
                    oy = cy0 + (H / 2 - cy0) * (pull * 0.78) + math.sin(ang) * (24 * (1.0 - pull))
                    sc = max(0.25, 1.0 - pull * 0.72)
                    cw, ch = 134 * sc, 42 * sc
                    ca = int(155 * (1.0 - pull * 0.85) * act_a)
                    if ca > 8:
                        draw.rounded_rectangle((ox - cw / 2, oy - ch / 2, ox + cw / 2, oy + ch / 2), radius=8, fill=(18, 28, 46, ca), outline=(96, 165, 250, ca), width=2)
                        if sc > 0.55:
                            draw_centered_text(draw, label, ox, oy - 9, f_chip, (186, 230, 253, ca), shadow=(0, 0, 0, 0))

                y_off = int((1.0 - ease_out_back(clamp(t / 0.75))) * 45)
                draw_pill(draw, "✦ NOVA FORMA DE CONQUISTAR CERTIFICAÇÕES ✦", W / 2, 205 + y_off, f_pill, (28, 19, 10, int(225 * act_a)), (245, 199, 98, int(230 * act_a)), (253, 230, 138, int(255 * act_a)))
                draw_centered_text(draw, "ESTUDE JOGANDO.", W / 2, 258 + y_off, f_big, (254, 243, 199, int(255 * act_a)))
                t2 = ease_out_cubic(clamp((t - 0.55) / 0.6))
                draw_centered_text(draw, "DOMINE A PROVA.", W / 2, 336 + int((1.0 - t2) * 32), f_big, (251, 191, 36, int(255 * t2 * act_a)))
                t3 = ease_out_cubic(clamp((t - 1.2) / 0.6))
                draw_centered_text(draw, "Transforme teoria densa em estratégia, ação e domínio real.", W / 2, 434, f_sub, (226, 212, 185, int(235 * t3 * act_a)))

            # ==============================================================
            # ACT 2 (4.5 – 10.0s): PORTAL DA TRANSFORMAÇÃO (5 CLASSES)
            # ==============================================================
            elif t < 10.0:
                dt = t - 4.5
                fade_in = ease_out_cubic(dt / 0.5)
                fade_out = 1.0 - ease_out_cubic((dt - 4.95) / 0.55)
                act_a = clamp(fade_in * fade_out)

                cx, cy = W / 2, H / 2 + 24
                frame.alpha_composite(glow_gold_lg, (int(cx) - 280, int(cy) - 280))
                draw_rotating_portal(draw, cx, cy, 175, t, (251, 191, 36), (125, 211, 252), alpha=0.88 * act_a)
                draw_rotating_portal(draw, cx, cy, 240, -t * 0.6, (217, 174, 86), (192, 132, 252), alpha=0.42 * act_a)

                if dt < 1.1:
                    sr = 40 + ease_out_cubic(dt / 1.1) * 440
                    sa = int(200 * (1.0 - dt / 1.1))
                    draw.ellipse((cx - sr, cy - sr, cx + sr, cy + sr), outline=(254, 243, 199, sa), width=5)

                draw_pill(draw, "✦ PORTAL DA TRANSFORMAÇÃO ✦", W / 2, 74, f_pill, (28, 19, 10, int(230 * act_a)), (245, 199, 98, int(235 * act_a)), (253, 230, 138, int(255 * act_a)))
                draw_centered_text(draw, "DE PROFISSIONAL A MESTRE", W / 2, 110, f_h44, (254, 243, 199, int(255 * act_a)))

                active_idx = int((dt / 5.0) * 5) % 5
                for i, (mname, mcol, mimg) in enumerate(medallions):
                    enter = ease_out_back(clamp((dt - i * 0.22) / 0.65))
                    angle = math.radians(-90 + i * 72 + dt * 16)
                    orbit_rx = 370 * enter
                    orbit_ry = 158 * enter
                    mx = cx + math.cos(angle) * orbit_rx
                    my = cy + 16 + math.sin(angle) * orbit_ry
                    is_focus = (i == active_idx)
                    draw.line((cx, cy, mx, my), fill=(*mcol, int((160 if is_focus else 58) * act_a)), width=3 if is_focus else 1)
                    if is_focus:
                        frame.alpha_composite(glow_gold_sm, (int(mx) - 130, int(my) - 130))
                    mw, mh = mimg.size
                    frame.alpha_composite(mimg, (int(mx - mw / 2), int(my - mh / 2)))
                    draw_pill(
                        draw,
                        mname,
                        mx,
                        my + mh / 2 + 16,
                        f_chip,
                        (18, 14, 10, int(235 * act_a)),
                        (*mcol, int((255 if is_focus else 160) * act_a)),
                        (254, 243, 199, int(255 * act_a)),
                        pad_x=12,
                        pad_y=4,
                    )

                draw_centered_text(draw, "5 CLASSES", cx, cy - 22, f_med, (253, 230, 138, int(245 * act_a)))
                draw_centered_text(draw, "ESCOLHA SEU AVATAR", cx, cy + 12, f_chip, (186, 230, 253, int(225 * act_a)))

            # ==============================================================
            # ACT 3 (10.0 – 15.5s): BATALHA PELO CONHECIMENTO (CIDADELA × CHEFE)
            # ==============================================================
            elif t < 15.5:
                dt = t - 10.0
                fade_in = ease_out_cubic(dt / 0.5)
                fade_out = 1.0 - ease_out_cubic((dt - 4.95) / 0.55)
                act_a = clamp(fade_in * fade_out)

                frame.alpha_composite(glow_cyan_lg, (95, 175))
                frame.alpha_composite(glow_purple_md, (830, 200))

                draw_pill(draw, "◆ BATALHA PELO CONHECIMENTO ◆", W / 2, 74, f_pill, (28, 19, 10, int(230 * act_a)), (245, 199, 98, int(235 * act_a)), (253, 230, 138, int(255 * act_a)))
                draw_centered_text(draw, "EVOLUA SUA CIDADELA A CADA VITÓRIA", W / 2, 110, f_h40, (254, 243, 199, int(255 * act_a)))

                # Left panel: Evolving HD Citadel Medallion (Era I -> II -> III -> IV)
                era_prog = clamp(dt / 4.4)
                era_num = min(4, 1 + int(era_prog * 3.99))
                era_names = ["ERA I · ALDEIA", "ERA II · FORTALEZA", "ERA III · CIDADELA", "ERA IV · IMPÉRIO"]
                bx0, by0, bx1, by1 = 76, 192, 515, 572
                cx_left, cy_left = (bx0 + bx1) / 2, 392
                draw.rounded_rectangle((bx0, by0, bx1, by1), radius=16, fill=(14, 20, 34, int(228 * act_a)), outline=(56, 189, 248, int(215 * act_a)), width=2)
                draw_centered_text(draw, "SUA CIDADELA", cx_left, by0 + 18, f_med, (186, 230, 253, int(255 * act_a)))
                draw_centered_text(draw, era_names[era_num - 1], cx_left, by0 + 52, f_small, (253, 230, 138, int(255 * act_a)))

                # Rotating aura ring + HD evolving castle medallion
                draw_rotating_portal(draw, cx_left, cy_left, 116, t * 1.1, (251, 191, 36), (56, 189, 248), alpha=0.82 * act_a)
                c_med = castle_medallions[era_num - 1]
                cw_m, ch_m = c_med.size
                frame.alpha_composite(c_med, (int(cx_left - cw_m / 2), int(cy_left - ch_m / 2)))

                # Era progress bar
                bar_w = int((bx1 - bx0 - 60) * era_prog)
                draw.rounded_rectangle((bx0 + 30, by1 - 44, bx1 - 30, by1 - 22), radius=10, fill=(8, 12, 20, 230), outline=(125, 211, 252, 170), width=1)
                if bar_w > 6:
                    draw.rounded_rectangle((bx0 + 30, by1 - 44, bx0 + 30 + bar_w, by1 - 22), radius=10, fill=(251, 191, 36, int(245 * act_a)))

                # Right panel: Boss Medallion Shattering under Golden Knowledge Bolts
                rx0, ry0, rx1, ry1 = 765, 192, 1204, 572
                boss_hp = clamp(1.0 - ease_out_cubic(clamp((dt - 0.4) / 4.1)))
                shake_x = int(math.sin(dt * 48) * 6) if (0.5 < dt < 4.5 and (dt % 0.95) < 0.25) else 0
                bcx, bcy = (rx0 + rx1) / 2 + shake_x, 392
                draw.rounded_rectangle((rx0 + shake_x, ry0, rx1 + shake_x, ry1), radius=16, fill=(26, 13, 24, int(228 * act_a)), outline=(244, 114, 182, int(215 * act_a)), width=2)
                draw_centered_text(draw, "CHEFE DE PROVA", bcx, ry0 + 18, f_med, (253, 164, 175, int(255 * act_a)))
                draw_centered_text(draw, "QUIMERA DA ALUCINAÇÃO" if boss_hp > 0.05 else "★ CHEFE DERROTADO! ★", bcx, ry0 + 52, f_small, (253, 230, 138, int(255 * act_a)))

                draw_rotating_portal(draw, bcx, bcy, 116, -t * 1.4, (244, 114, 182), (192, 132, 252), alpha=max(0.28, boss_hp) * act_a)
                bw_m, bh_m = boss_medallion.size
                frame.alpha_composite(boss_medallion, (int(bcx - bw_m / 2), int(bcy - bh_m / 2)))
                # Boss HP badge overlaid cleanly at bottom of boss medallion
                draw_pill(draw, f"ESCUDO: {int(boss_hp * 100)}%", bcx, bcy + 94, f_chip, (24, 10, 18, int(235 * act_a)), (244, 114, 182, int(240 * act_a)), (254, 243, 199, int(255 * act_a)), pad_x=14, pad_y=4)

                # Boss HP bar
                hp_w = int((rx1 - rx0 - 60) * boss_hp)
                draw.rounded_rectangle((rx0 + 30 + shake_x, ry1 - 44, rx1 - 30 + shake_x, ry1 - 22), radius=10, fill=(14, 8, 14, 230), outline=(244, 114, 182, 170), width=1)
                if hp_w > 6:
                    draw.rounded_rectangle((rx0 + 30 + shake_x, ry1 - 44, rx0 + 30 + shake_x + hp_w, ry1 - 22), radius=10, fill=(244, 63, 94, int(245 * act_a)))

                # Center animated golden lightning bolt & jagged arc + combat callouts!
                bolt_phase = (dt % 0.95) / 0.95
                bolt_x = bx1 + 12 + ease_out_cubic(bolt_phase) * (rx0 - bx1 - 24)
                bolt_y = 390 + math.sin(bolt_phase * 6.28) * 22
                mid_x = (bx1 + 12 + bolt_x) / 2
                mid_y = 390 + math.sin(dt * 32) * 18
                draw.line([(bx1 + 10, 390), (mid_x, mid_y), (bolt_x, bolt_y)], fill=(251, 191, 36, int(230 * act_a)), width=6)
                draw.line([(bx1 + 10, 390), (mid_x, mid_y), (bolt_x, bolt_y)], fill=(255, 255, 255, int(245 * act_a)), width=2)
                draw.ellipse((bolt_x - 14, bolt_y - 14, bolt_x + 14, bolt_y + 14), fill=(254, 243, 199, int(250 * act_a)))

                callouts = ["★ ACERTO CRÍTICO!", "✦ SEQUÊNCIA ×5!", "◆ ATAQUE IMPERIAL!", "▲ +250 PONTOS!"]
                c_idx = int(dt / 1.1) % len(callouts)
                c_rise = (dt % 1.1) * 32
                draw_pill(draw, callouts[c_idx], W / 2, 298 - c_rise, f_pill, (42, 26, 8, int(240 * act_a)), (251, 191, 36, int(250 * act_a)), (254, 243, 199, int(255 * act_a)))

                draw_centered_text(draw, "Cenários reais de exame · Revisão inteligente · Simulados oficiais", W / 2, 622, f_sub, (226, 212, 185, int(235 * act_a)))

            # ==============================================================
            # ACT 4 (15.5 – 20.0s): GOOGLE CLOUD & ANTHROPIC + EQUIPE AO VIVO
            # ==============================================================
            elif t < 20.0:
                dt = t - 15.5
                fade_in = ease_out_cubic(dt / 0.5)
                fade_out = 1.0 - ease_out_cubic((dt - 3.95) / 0.55)
                act_a = clamp(fade_in * fade_out)

                lx, ly = 345, 346
                rx, ry = 935, 346
                frame.alpha_composite(glow_cyan_lg, (lx - 240, ly - 240))
                frame.alpha_composite(glow_terra_lg, (rx - 240, ry - 240))
                draw_rotating_portal(draw, lx, ly, 146, t * 1.1, (56, 189, 248), (186, 230, 253), alpha=0.88 * act_a)
                draw_rotating_portal(draw, rx, ry, 146, -t * 1.1, (234, 118, 72), (253, 211, 152), alpha=0.88 * act_a)

                draw_pill(draw, "✦ MÚLTIPLOS REINOS & DESAFIO EM EQUIPE ✦", W / 2, 74, f_pill, (28, 19, 10, int(230 * act_a)), (245, 199, 98, int(235 * act_a)), (253, 230, 138, int(255 * act_a)))
                draw_centered_text(draw, "12 TRILHAS · 100% NA NUVEM", W / 2, 110, f_h42, (254, 243, 199, int(255 * act_a)))

                draw_centered_text(draw, "GOOGLE CLOUD", lx, ly - 24, f_portal_lbl, (186, 230, 253, int(255 * act_a)))
                draw_centered_text(draw, "7 CERTIFICAÇÕES", lx, ly + 8, f_chip, (253, 230, 138, int(235 * act_a)))
                draw_centered_text(draw, "ANTHROPIC CLAUDE", rx, ry - 24, f_portal_lbl, (253, 186, 116, int(255 * act_a)))
                draw_centered_text(draw, "5 CERTIFICAÇÕES", rx, ry + 8, f_chip, (253, 230, 138, int(235 * act_a)))

                g_chips = ["GAIL", "CDL", "ACE", "PCA", "PMLE", "PDE", "PCSE"]
                for i, code in enumerate(g_chips):
                    ang = math.radians(i * (360 / len(g_chips)) + dt * 36)
                    cxp = lx + math.cos(ang) * 198
                    cyp = ly + math.sin(ang) * 140
                    bg = (6, 78, 59, int(245 * act_a)) if code == "GAIL" else (14, 30, 46, int(225 * act_a))
                    bd = (52, 211, 153, int(255 * act_a)) if code == "GAIL" else (56, 189, 248, int(210 * act_a))
                    draw_pill(draw, code, cxp, cyp, f_chip, bg, bd, (254, 243, 199, int(255 * act_a)), pad_x=12, pad_y=4)

                a_chips = ["CCAO-F", "CCAR-F", "CCAR-P", "CCDV-F", "CCDV-P"]
                for i, code in enumerate(a_chips):
                    ang = math.radians(i * (360 / len(a_chips)) - dt * 36)
                    cxp = rx + math.cos(ang) * 202
                    cyp = ry + math.sin(ang) * 140
                    draw_pill(draw, code, cxp, cyp, f_chip, (44, 20, 12, int(235 * act_a)), (234, 118, 72, int(230 * act_a)), (254, 243, 199, int(255 * act_a)), pad_x=12, pad_y=4)

                lb_prog = ease_out_cubic(clamp(dt / 2.2))
                draw.rounded_rectangle((220, 540, W - 220, 664), radius=14, fill=(16, 13, 10, int(235 * act_a)), outline=(217, 174, 86, int(215 * act_a)), width=2)
                draw_centered_text(draw, "★ CLASSIFICAÇÃO DA EQUIPE & SALAS MULTIJOGADOR AO VIVO ★", W / 2, 554, f_chip, (253, 230, 138, int(245 * act_a)))
                podium = [("1º · Arquiteta Quântica", 0.92, (251, 191, 36)), ("2º · Mago de Prompts", 0.78, (125, 211, 252)), ("3º · Guardiã da Ética", 0.65, (52, 211, 153))]
                for idx_p, (plab, pct, pcol) in enumerate(podium):
                    py = 584 + idx_p * 24
                    draw.ellipse((242, py + 4, 254, py + 16), fill=(*pcol, int(245 * act_a)))
                    draw.text((264, py), plab, font=f_chip, fill=(245, 235, 215, int(245 * act_a)))
                    bw = int(495 * pct * lb_prog)
                    draw.rounded_rectangle((495, py + 3, 990, py + 17), radius=6, fill=(26, 20, 14, 220))
                    if bw > 6:
                        draw.rounded_rectangle((495, py + 3, 495 + bw, py + 17), radius=6, fill=(*pcol, int(235 * act_a)))

            # ==============================================================
            # ACT 5 (20.0 – 24.0s): GRAN FINALE — JOGO DA CERTIFICAÇÃO
            # ==============================================================
            else:
                dt = t - 20.0
                fade_in = ease_out_cubic(dt / 0.65)
                act_a = clamp(fade_in)

                cx, cy = W / 2, H / 2 - 12
                frame.alpha_composite(glow_gold_lg, (int(cx) - 280, int(cy) - 280))
                draw_rotating_portal(draw, cx, cy, 245, t * 0.7, (251, 191, 36), (254, 243, 199), alpha=0.65 * act_a)

                if dt < 0.85:
                    fa = int(170 * (1.0 - dt / 0.85))
                    draw.rectangle((0, 0, W, H), fill=(254, 243, 199, fa))

                y_shift = int((1.0 - ease_out_back(clamp(dt / 0.85))) * 35)
                draw_pill(draw, "✦ PORTAL DAS CERTIFICAÇÕES EM IA & NUVEM ✦", W / 2, 186 + y_shift, f_pill, (28, 19, 10, int(235 * act_a)), (245, 199, 98, int(245 * act_a)), (253, 230, 138, int(255 * act_a)))

                draw_centered_text(draw, "JOGO DA", W / 2, 232 + y_shift, f_serif62, (254, 243, 199, int(255 * act_a)))
                draw_centered_text(draw, "CERTIFICAÇÃO", W / 2, 304 + y_shift, f_hero, (251, 191, 36, int(255 * act_a)))

                line_half = int(285 * ease_out_cubic(clamp((dt - 0.35) / 0.7)))
                if line_half > 4:
                    draw.line((W / 2 - line_half, 404, W / 2 + line_half, 404), fill=(251, 191, 36, int(240 * act_a)), width=3)

                sub_a = ease_out_cubic(clamp((dt - 0.55) / 0.65))
                draw_centered_text(draw, "DE PROFISSIONAL A MESTRE CERTIFICADO", W / 2, 424, f_med, (253, 230, 138, int(255 * sub_a)))

                cta_a = ease_out_cubic(clamp((dt - 1.1) / 0.65))
                pulse = 1.0 + 0.04 * math.sin(dt * 5.0)
                draw_pill(
                    draw,
                    "✦ ESCOLHA SUA TRILHA · CONQUISTE SUA CERTIFICAÇÃO ✦",
                    W / 2,
                    506,
                    f_small,
                    (122, 82, 22, int(240 * cta_a)),
                    (254, 243, 199, int(245 * cta_a)),
                    (255, 251, 235, int(255 * cta_a)),
                    pad_x=int(26 * pulse),
                    pad_y=12,
                )

            if t < 0.35:
                fa = int(255 * (1.0 - t / 0.35))
                draw.rectangle((0, 0, W, H), fill=(5, 8, 14, fa))

            proc.stdin.write(frame.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
        stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        rc = proc.wait()
        if rc != 0:
            raise RuntimeError(f"FFmpeg rawvideo encode failed ({rc}):\n{stderr[-1200:]}")


def probe_has_audio(path: Path) -> bool:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_type", "-of", "csv=p=0", str(path)],
        capture_output=True,
        text=True,
    )
    return bool(r.stdout.strip())


def mux_hybrid_3_4_5(base_mg_video: Path, final_out: Path) -> None:
    """
    Combines Motion Graphics base (Opção 3) + optional Veo 3 clips (Opção 4)
    + optional Presenter video (Opção 5) + epic BGM soundtrack!
    """
    veo_transform = MEDIA_INPUTS / "veo_transform.mp4"
    veo_battle = MEDIA_INPUTS / "veo_battle.mp4"
    veo_realms = MEDIA_INPUTS / "veo_realms.mp4"
    presenter = MEDIA_INPUTS / "apresentador.mp4"

    inputs: List[str] = ["-i", str(base_mg_video), "-stream_loop", "-1", "-i", str(BGM_MP3)]
    v_label = "[0:v]"
    filter_parts: List[str] = []
    next_idx = 2

    # Optional Opção 4 (Veo 3) clips blended cleanly under kinetic border during Acts 2, 3, 4
    veo_slots = [
        (veo_transform, 4.5, 10.0, "veo2"),
        (veo_battle, 10.0, 15.5, "veo3"),
        (veo_realms, 15.5, 20.0, "veo4"),
    ]
    for clip_path, t_start, t_end, tag in veo_slots:
        if clip_path.exists():
            print(f"[Opção 4 · Veo 3] Encaixando {clip_path.name} em {t_start:.1f}s–{t_end:.1f}s")
            inputs += ["-stream_loop", "-1", "-i", str(clip_path)]
            idx = next_idx
            next_idx += 1
            dur = t_end - t_start
            filter_parts.append(
                f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
                f"trim=duration={dur:.2f},setpts=PTS-STARTPTS+{t_start:.2f}/TB,format=rgba,"
                f"colorchannelmixer=aa=0.72[{tag}v];"
                f"{v_label}[{tag}v]overlay=0:0:enable='between(t,{t_start:.2f},{t_end:.2f})'[{tag}out]"
            )
            v_label = f"[{tag}out]"

    # Optional Opção 5 (Apresentador / Mestre falando em PT-BR) Picture-in-Picture + audio ducking!
    a_label = "[bgm_out]"
    if presenter.exists():
        print(f"[Opção 5 · Apresentador] Encaixando {presenter.name} em moldura Picture-in-Picture com ducking de trilha!")
        inputs += ["-i", str(presenter)]
        p_idx = next_idx
        next_idx += 1
        # Crisp rounded studio PiP in bottom-right corner (320x180 with gold border)
        filter_parts.append(
            f"[{p_idx}:v]scale=320:180:force_original_aspect_ratio=increase,crop=320:180,fps={FPS},"
            f"pad=328:188:4:4:color=#f5c762[pip];"
            f"{v_label}[pip]overlay=W-w-28:H-h-28:shortest=0[v_pip]"
        )
        v_label = "[v_pip]"
        if probe_has_audio(presenter):
            filter_parts.append(
                f"[{p_idx}:a]aresample=44100,volume=1.18,asplit=2[vsc][vmix];"
                f"[1:a]aresample=44100,atrim=0:{DURATION:.2f},volume=0.30,afade=t=in:st=0:d=0.6,afade=t=out:st={DURATION-1.2:.2f}:d=1.2[bgm_raw];"
                f"[bgm_raw][vsc]sidechaincompress=threshold=0.04:ratio=4.5:attack=40:release=420[bgm_duck];"
                f"[bgm_duck][vmix]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[bgm_out]"
            )
        else:
            filter_parts.append(
                f"[1:a]aresample=44100,atrim=0:{DURATION:.2f},volume=0.58,afade=t=in:st=0:d=0.6,afade=t=out:st={DURATION-1.4:.2f}:d=1.4[bgm_out]"
            )
    else:
        filter_parts.append(
            f"[1:a]aresample=44100,atrim=0:{DURATION:.2f},volume=0.62,afade=t=in:st=0:d=0.6,afade=t=out:st={DURATION-1.4:.2f}:d=1.4[bgm_out]"
        )

    final_out.parent.mkdir(parents=True, exist_ok=True)
    v_map = "0:v" if v_label == "[0:v]" else v_label
    cmd = ["ffmpeg", "-y", *inputs]
    if filter_parts:
        cmd += ["-filter_complex", ";".join(filter_parts)]
    cmd += [
        "-map", v_map,
        "-map", a_label,
        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "160k",
        "-t", f"{DURATION:.2f}",
        str(final_out),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg mux failed:\n{res.stderr[-1500:]}")


def main() -> None:
    if not BGM_MP3.exists():
        raise FileNotFoundError(f"Trilha sonora não encontrada: {BGM_MP3}")
    with tempfile.TemporaryDirectory() as tmpdir:
        mg_raw = Path(tmpdir) / "mg_base.mp4"
        print("Renderizando Motion Graphics 30fps (1280x720, 24.0s, 100% português)...")
        render_pure_motion_graphics(mg_raw)
        print("Aplicando trilha épica e verificando clipes opcionais (Veo 3 / Apresentador)...")
        mux_hybrid_3_4_5(mg_raw, OUT_MP4)
    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"OK! Gerado {OUT_MP4} ({size_mb:.2f} MB, {DURATION:.1f}s)")


if __name__ == "__main__":
    main()
