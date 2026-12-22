#!/usr/bin/env python3
"""
Jogo da Certificação — Compositor Cinematográfico da Forja do Mestre (Opção F: Coruja da Sabedoria)

Produz duas aberturas oficiais em HD 1280x720 (30fps, H.264 + AAC 192k), SEM narração comercial,
combinando o Logo Oficial (Coruja da Sabedoria), cenas da Forja do Brasão, cenas reais do jogo,
as 4 frases de impacto cinéticas, bigorna, efeitos sonoros e gritos de vitória:

  1. artifacts/video/intro_longa.mp4 (24.0s — 1ª visita & botão "Abertura Completa"):
       0.0 -  3.5s : Assinatura do Logo Oficial (JOGO DA CERTIFICAÇÃO · Coruja da Sabedoria)
       3.5 -  9.0s : Ouro líquido no molde da Coruja -> Bigorna #1 -> Mapa real + Cidadela Era I->II
                     Frase: "DESPERTE O CONHECIMENTO."
       9.0 - 14.4s : Bigorna #2 (martelo + faíscas) -> Arena RAG + Chefe -> Arena Agentes + "ATAQUE IMPERIAL!" -> Cidadela Era IV + "AVANTE!"
                     Frase: "SUPERE CADA DESAFIO."
      14.4 - 19.2s : Gemas Google/Anthropic travando no Astrolábio da Coruja -> 5 Mestres na Cidadela + Gritos de VITÓRIA!!
                     Frase: "CONQUISTE OS REINOS."
      19.2 - 24.0s : Golpe Final da Bigorna -> Brasão Oficial Completo + Brilho Volumétrico
                     Frase: "FORJE O SEU TÍTULO DE MESTRE."

  2. artifacts/video/intro_curta.mp4 (6.0s — entrada rápida nas visitas seguintes):
       0.0 -  1.8s : Golpe monumental do martelo na bigorna forjando o Brasão da Coruja
       1.8 -  6.0s : Clarão dourado -> Logo Oficial + "FORJE O SEU TÍTULO DE MESTRE." + clarim triunfal
"""
from __future__ import annotations

import math
import os
import random
import subprocess
import tempfile
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FORGE_DIR = ROOT / "media_inputs" / "forge"
FORGE_AUD = FORGE_DIR / "audio"
EMPIRES_DIR = ROOT / "public" / "assets" / "empires"
BGM_DIR = ROOT / "public" / "audio" / "bgm"
BATTLE_AUD = ROOT / "public" / "audio" / "battle"
OUT_LONG = ROOT / "artifacts" / "video" / "intro_longa.mp4"
OUT_SHORT = ROOT / "artifacts" / "video" / "intro_curta.mp4"

W, H = 1280, 720
FPS = 30

FONT_SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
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


def ease_in_out(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def load_cover(path: Path, scale_extra: float = 1.16) -> Image.Image:
    """Loads an image oversized slightly so smooth Ken Burns pan/zoom & camera shake stay razor-sharp."""
    im = Image.open(path).convert("RGB")
    tw, th = int(W * scale_extra), int(H * scale_extra)
    iw, ih = im.size
    ratio = max(tw / iw, th / ih)
    nw, nh = int(round(iw * ratio)), int(round(ih * ratio))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    return im


def sample_camera(
    img: Image.Image,
    zoom: float = 1.0,
    pan_x: float = 0.0,
    pan_y: float = 0.0,
    shake_x: float = 0.0,
    shake_y: float = 0.0,
    brightness: float = 1.0,
) -> Image.Image:
    """Crops and scales an oversized frame with sub-pixel smooth zoom, pan, and camera-shake."""
    iw, ih = img.size
    # Viewport crop dimensions in source pixels
    # Base fit covers W x H centered
    base_scale = min(iw / W, ih / H)
    vw = (W * base_scale) / max(0.5, zoom)
    vh = (H * base_scale) / max(0.5, zoom)
    cx = iw * 0.5 + pan_x * base_scale + shake_x * base_scale
    cy = ih * 0.5 + pan_y * base_scale + shake_y * base_scale
    x0 = clamp(cx - vw * 0.5, 0.0, max(0.0, iw - vw))
    y0 = clamp(cy - vh * 0.5, 0.0, max(0.0, ih - vh))
    crop = img.crop((x0, y0, x0 + vw, y0 + vh)).resize((W, H), Image.Resampling.BILINEAR)
    if abs(brightness - 1.0) > 0.015:
        crop = ImageEnhance.Brightness(crop).enhance(brightness)
    return crop


def make_vignette() -> Image.Image:
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(vig, "RGBA")
    # Dark cinematic letterbox gradient top & bottom
    for y in range(96):
        a = int(170 * ((1.0 - y / 96.0) ** 1.7))
        draw.line((0, y, W, y), fill=(5, 7, 12, a))
    for y in range(150):
        a = int(215 * ((y / 149.0) ** 1.55))
        draw.line((0, H - 150 + y, W, H - 150 + y), fill=(5, 7, 12, a))
    return vig


def make_spark_pool(seed: int = 777, count: int = 90):
    rng = random.Random(seed)
    sparks = []
    for _ in range(count):
        sparks.append((
            rng.uniform(0, W),
            rng.uniform(0, H),
            rng.uniform(45, 165),   # upward speed px/s
            rng.uniform(-35, 35),   # horizontal drift
            rng.uniform(1.6, 4.8),  # radius
            rng.uniform(0, 6.28),   # phase
            rng.choice([(254, 240, 138), (251, 191, 36), (251, 146, 60), (125, 211, 252)]),
        ))
    return sparks


def draw_embers(draw: ImageDraw.ImageDraw, sparks, t: float, intensity: float = 1.0, burst_t: float = -1.0) -> None:
    if intensity <= 0.02:
        return
    for x0, y0, vy, vx, rad, ph, col in sparks:
        x = (x0 + vx * t + math.sin(t * 2.1 + ph) * 22.0) % W
        y = (y0 - vy * t) % H
        twinkle = 0.55 + 0.45 * math.sin(t * 6.5 + ph)
        a = int(clamp(210 * intensity * twinkle, 0, 245))
        r = rad * (1.0 + (0.45 if 0 <= burst_t < 0.45 else 0.0))
        draw.ellipse((x - r, y - r, x + r, y + r), fill=(*col, a))

    # Explosive radial shockwave sparks right on anvil impacts
    if 0.0 <= burst_t < 0.65:
        p = burst_t / 0.65
        ep = ease_out_cubic(p)
        ring_r = 40 + ep * 560
        ring_a = int(200 * (1.0 - p) ** 1.6)
        draw.ellipse(
            (W / 2 - ring_r, H / 2 - ring_r * 0.72, W / 2 + ring_r, H / 2 + ring_r * 0.72),
            outline=(254, 240, 138, ring_a),
            width=max(2, int(8 * (1.0 - p))),
        )
        for k in range(28):
            ang = (k / 28.0) * math.pi * 2.0 + (k % 3) * 0.11
            dist = 30 + ep * (260 + (k % 5) * 95)
            sx = W / 2 + math.cos(ang) * dist
            sy = H / 2 + math.sin(ang) * dist * 0.68
            tx = W / 2 + math.cos(ang) * max(0, dist - 28 * (1.0 - p))
            ty = H / 2 + math.sin(ang) * max(0, dist - 28 * (1.0 - p)) * 0.68
            sa = int(245 * (1.0 - p) ** 1.2)
            draw.line((tx, ty, sx, sy), fill=(254, 243, 199, sa), width=3)


def draw_kinetic_phrase(
    draw: ImageDraw.ImageDraw,
    phrase: str,
    local_t: float,
    dur: float,
    font_main: ImageFont.FreeTypeFont,
    y_pos: int = 596,
    accent: Tuple[int, int, int] = (251, 191, 36),
    subtitle_mode: bool = False,
) -> None:
    if local_t < 0 or local_t > dur:
        return
    a_in = ease_out_cubic(local_t / 0.28)
    a_out = clamp((dur - local_t) / 0.35)
    alpha = clamp(a_in * a_out)
    if alpha <= 0.02:
        return

    # Subtle impact slam settle (drops 16px into place during first 0.24s)
    dy = int((1.0 - ease_out_cubic(local_t / 0.24)) * 18)
    y = y_pos + dy

    bbox = draw.textbbox((0, 0), phrase, font=font_main)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (W - tw) / 2.0

    # Sleek obsidian translucent cinema ribbon behind phrase for 100% contrast
    if not subtitle_mode:
        pad_x = 46
        pad_y = 14
        rx0, ry0, rx1, ry1 = x - pad_x, y - pad_y, x + tw + pad_x, y + th + pad_y + 4
        draw.rounded_rectangle(
            (rx0, ry0, rx1, ry1),
            radius=8,
            fill=(8, 10, 16, int(188 * alpha)),
            outline=(*accent, int(195 * alpha)),
            width=2,
        )
        # Glowing top & bottom hairline sweep
        line_w = int((tw * 0.56) * ease_out_cubic(local_t / 0.42))
        if line_w > 6:
            draw.line((W / 2 - line_w, ry0, W / 2 + line_w, ry0), fill=(254, 243, 199, int(235 * alpha)), width=2)
            draw.line((W / 2 - line_w, ry1, W / 2 + line_w, ry1), fill=(*accent, int(200 * alpha)), width=2)
    else:
        line_w = int((tw * 0.52) * ease_out_cubic(local_t / 0.45))
        if line_w > 6:
            draw.line((W / 2 - line_w, y - 10, W / 2 + line_w, y - 10), fill=(*accent, int(215 * alpha)), width=2)

    # Heavy dark cinema drop shadow + glowing gold rim + cream-gold face
    draw.text((x + 3, y + 3), phrase, font=font_main, fill=(0, 0, 0, int(245 * alpha)))
    draw.text((x - 1, y - 1), phrase, font=font_main, fill=(*accent, int(130 * alpha)))
    draw.text((x, y), phrase, font=font_main, fill=(254, 243, 199, int(255 * alpha)))


def draw_light_sweep(img_rgba: Image.Image, frac: float, alpha_max: int = 85) -> None:
    """Sweeps a soft Gaussian-blurred diagonal golden specular sheen across the logo/crest."""
    if frac < 0.0 or frac > 1.0:
        return
    sw, sh = W // 4, H // 4
    ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    cx = (-260 + frac * (W + 520)) / 4.0
    a = int(alpha_max * math.sin(frac * math.pi))
    pts = [(cx - 28, 0), (cx + 16, 0), (cx - 32, sh), (cx - 76, sh)]
    d.polygon(pts, fill=(254, 243, 199, a))
    ov = ov.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.Resampling.BILINEAR)
    img_rgba.alpha_composite(ov)


def key_dark_backdrop(im_rgba: Image.Image, thresh: int = 34) -> Image.Image:
    """Removes solid black studio backdrops from sprite assets via border flood-fill + soft edge feather."""
    from collections import deque

    im = im_rgba.convert("RGBA")
    w, h = im.size
    px = im.load()
    visited = bytearray(w * h)
    bg_mask = bytearray(w * h)
    q: deque[Tuple[int, int]] = deque()

    def is_dark(x: int, y: int) -> bool:
        r, g, b, a = px[x, y]
        return a < 30 or (max(r, g, b) <= thresh)

    for x in range(w):
        for y in (0, h - 1):
            idx = y * w + x
            if not visited[idx] and is_dark(x, y):
                visited[idx] = 1
                bg_mask[idx] = 1
                q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            idx = y * w + x
            if not visited[idx] and is_dark(x, y):
                visited[idx] = 1
                bg_mask[idx] = 1
                q.append((x, y))

    while q:
        cx, cy = q.popleft()
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                idx = ny * w + nx
                if not visited[idx]:
                    visited[idx] = 1
                    if is_dark(nx, ny):
                        bg_mask[idx] = 1
                        q.append((nx, ny))

    alpha = Image.new("L", (w, h), 255)
    apx = alpha.load()
    for y in range(h):
        row = y * w
        for x in range(w):
            if bg_mask[row + x]:
                apx[x, y] = 0
            else:
                r, g, b, a = px[x, y]
                lum = max(r, g, b)
                if lum < thresh + 14:
                    # Soft roll-off on dark fringes next to background
                    apx[x, y] = int(a * clamp((lum - thresh * 0.5) / (thresh * 0.5 + 14.0)))
                else:
                    apx[x, y] = a

    # Slight feather so edges integrate organically into lighting
    alpha = alpha.filter(ImageFilter.GaussianBlur(1.4))
    out = im.copy()
    out.putalpha(alpha)
    return out


def paste_with_aura(bg: Image.Image, sprite: Image.Image, x: int, y: int, aura_rgb: Tuple[int, int, int], aura_alpha: int = 125) -> None:
    """Composites a keyed sprite onto bg with a soft cinema rim-glow behind it."""
    sw, sh = sprite.size
    a_ch = sprite.split()[3]
    glow = Image.new("RGBA", (sw + 40, sh + 40), (*aura_rgb, 0))
    ga = Image.new("L", (sw + 40, sh + 40), 0)
    ga.paste(a_ch, (20, 20))
    ga = ga.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * (aura_alpha / 255.0)))
    glow.putalpha(ga)
    bg.alpha_composite(glow, (x - 20, y - 20))
    bg.alpha_composite(sprite, (x, y))


def make_arena_composite(arena_path: Path, boss_path: Path, ally_path: Path | None = None) -> Image.Image:
    """Builds a high-impact 16:9 gameplay combat montage frame with clean keyed sprites and glowing clash aura."""
    bg = load_cover(arena_path, scale_extra=1.18).convert("RGBA")
    # Darken arena slightly so hero & boss pop with dramatic cinema contrast
    bg = ImageEnhance.Brightness(bg).enhance(0.76)
    bw, bh = bg.size

    boss_raw = key_dark_backdrop(Image.open(boss_path), thresh=36)
    b_h = int(bh * 0.64)
    b_w = int(boss_raw.width * (b_h / boss_raw.height))
    boss = boss_raw.resize((b_w, b_h), Image.Resampling.LANCZOS)
    paste_with_aura(bg, boss, int(bw * 0.53), int(bh * 0.14), (244, 63, 94), aura_alpha=150)

    if ally_path and ally_path.exists():
        ally_raw = key_dark_backdrop(Image.open(ally_path), thresh=34)
        a_h = int(bh * 0.56)
        a_w = int(ally_raw.width * (a_h / ally_raw.height))
        ally = ally_raw.resize((a_w, a_h), Image.Resampling.LANCZOS)
        paste_with_aura(bg, ally, int(bw * 0.13), int(bh * 0.21), (56, 189, 248), aura_alpha=155)

    return bg.convert("RGB")


def make_castle_composite(castle_path: Path, backdrop_path: Path, aura_rgb: Tuple[int, int, int]) -> Image.Image:
    """Composites an evolving citadel sprite onto an atmospheric dusk realm backdrop (zero harsh black sky)."""
    bg = load_cover(backdrop_path, scale_extra=1.18).convert("RGBA")
    bg = bg.filter(ImageFilter.GaussianBlur(5))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    bw, bh = bg.size

    castle_raw = key_dark_backdrop(Image.open(castle_path), thresh=30)
    c_h = int(bh * 0.78)
    c_w = int(castle_raw.width * (c_h / castle_raw.height))
    castle = castle_raw.resize((c_w, c_h), Image.Resampling.LANCZOS)
    paste_with_aura(bg, castle, (bw - c_w) // 2, int(bh * 0.08), aura_rgb, aura_alpha=135)
    return bg.convert("RGB")



_PREINTRO_HALO_CACHE: Image.Image | None = None


def get_preintro_halo() -> Image.Image:
    global _PREINTRO_HALO_CACHE
    if _PREINTRO_HALO_CACHE is None:
        sw, sh = W // 4, H // 4
        ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov, "RGBA")
        d.ellipse((sw * 0.18, sh * 0.22, sw * 0.82, sh * 0.78), fill=(120, 82, 22, 42))
        d.ellipse((sw * 0.32, sh * 0.34, sw * 0.68, sh * 0.66), fill=(195, 140, 42, 34))
        _PREINTRO_HALO_CACHE = ov.filter(ImageFilter.GaussianBlur(26)).resize((W, H), Image.Resampling.BILINEAR)
    return _PREINTRO_HALO_CACHE


def draw_studio_preintro(frame: Image.Image, t: float, f_small: ImageFont.FreeTypeFont, f_name: ImageFont.FreeTypeFont, f_quote: ImageFont.FreeTypeFont) -> None:
    """Renders the AAA game-studio 2-card pure-obsidian black-screen pre-intro (0.0s - 5.0s):
       Card 1 (0.08 - 2.48s): UMA PRODUÇÃO DE / FABIO LASALVIA
       Card 2 (2.55 - 4.92s): "Para quem transforma estudo em conquista."
    """
    # Velvet soft golden aura alpha-composited onto pure cinema black (zero hard ovals!)
    frame.alpha_composite(get_preintro_halo())

    txt_ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(txt_ov, "RGBA")

    if 0.08 <= t <= 2.48:
        lt = t - 0.08
        dur_c = 2.40
        alpha = clamp(ease_out_cubic(lt / 0.45) * clamp((dur_c - lt) / 0.42))
        if alpha > 0.02:
            lbl = "U M A   P R O D U Ç Ã O   D E"
            bb1 = draw.textbbox((0, 0), lbl, font=f_small)
            w1 = bb1[2] - bb1[0]
            x1, y1 = (W - w1) / 2.0, 270
            draw.text((x1, y1), lbl, font=f_small, fill=(217, 181, 108, int(225 * alpha)))

            name = "FABIO LASALVIA"
            bb2 = draw.textbbox((0, 0), name, font=f_name)
            w2, h2 = bb2[2] - bb2[0], bb2[3] - bb2[1]
            x2, y2 = (W - w2) / 2.0, 314
            draw.text((x2 + 3, y2 + 3), name, font=f_name, fill=(0, 0, 0, int(235 * alpha)))
            draw.text((x2 - 1, y2 - 1), name, font=f_name, fill=(245, 199, 98, int(135 * alpha)))
            draw.text((x2, y2), name, font=f_name, fill=(254, 243, 199, int(255 * alpha)))

            rule_w = int(210 * ease_out_cubic(lt / 0.75))
            ry = y2 + h2 + 36
            if rule_w > 12:
                draw.line((W / 2 - rule_w, ry, W / 2 - 16, ry), fill=(245, 199, 98, int(195 * alpha)), width=2)
                draw.line((W / 2 + 16, ry, W / 2 + rule_w, ry), fill=(245, 199, 98, int(195 * alpha)), width=2)
                draw.polygon([(W / 2, ry - 5), (W / 2 + 5, ry), (W / 2, ry + 5), (W / 2 - 5, ry)], fill=(254, 240, 138, int(235 * alpha)))
        frame.alpha_composite(txt_ov)

        sweep_c1 = (lt - 0.35) / 1.55
        if 0.0 <= sweep_c1 <= 1.0:
            draw_light_sweep(frame, sweep_c1, alpha_max=34)

    elif 2.55 <= t <= 4.92:
        lt = t - 2.55
        dur_c = 2.37
        alpha = clamp(ease_out_cubic(lt / 0.42) * clamp((dur_c - lt) / 0.36))
        if alpha > 0.02:
            quote = "“Para quem transforma estudo em conquista.”"
            bb = draw.textbbox((0, 0), quote, font=f_quote)
            tw, th = bb[2] - bb[0], bb[3] - bb[1]
            dy = int((1.0 - ease_out_cubic(lt / 1.8)) * 8)
            qx, qy = (W - tw) / 2.0, (H - th) / 2.0 - 8 + dy
            draw.text((qx + 2, qy + 2), quote, font=f_quote, fill=(0, 0, 0, int(220 * alpha)))
            draw.text((qx, qy), quote, font=f_quote, fill=(252, 241, 214, int(250 * alpha)))

            rw = int(165 * ease_out_cubic(lt / 0.70))
            ry = qy + th + 30
            if rw > 8:
                draw.line((W / 2 - rw, ry, W / 2 + rw, ry), fill=(245, 199, 98, int(165 * alpha)), width=1)
        frame.alpha_composite(txt_ov)

        sweep_c2 = (lt - 0.30) / 1.65
        if 0.0 <= sweep_c2 <= 1.0:
            draw_light_sweep(frame, sweep_c2, alpha_max=28)


def mix_audio_long(out_wav: Path) -> None:
    """Builds the 30.0s AAA studio opening audio:
       0.0 - 5.0s  : Deep cinematic studio swell under Fabio Lasalvia + manifesto cards
       5.0 - 30.0s : Vibrant orchestral trailer score (Dramatic Trailer by Rafael Krux) DOMINATING,
                     layered with heavy pitch-dropped real blacksmith steel strikes & subtle distant victory cries!
    """
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-i", str(FORGE_AUD / "sfx_preintro_swell.wav"),                     # 0: 0.0-5.1s deep obsidian studio swell
        "-ss", "58.00", "-t", "25.0", "-i", str(FORGE_AUD / "dramatic_trailer.ogg"),  # 1: 5.0-30.0s HERO vibrant orchestral score!
        "-i", str(FORGE_AUD / "sfx_real_hammer.wav"),                        # 2: real heavy forged-iron hit (0% cartoon!)
        "-i", str(BATTLE_AUD / "evt_imperial.mp3"),                          # 3: distant battle call
        "-i", str(FORGE_AUD / "cry_mestre.mp3"),                             # 4: distant "AVANTE!!"
        "-i", str(FORGE_AUD / "cry_vitoria_1.mp3"),                          # 5: distant squad "VITÓRIA!!"
        "-i", str(FORGE_AUD / "cry_vitoria_fem.mp3"),                        # 6: distant squad female "VITÓRIA!!"
        "-i", str(FORGE_AUD / "cry_vitoria_2.mp3"),                          # 7: distant squad "PELA VITÓRIA!!"
        "-filter_complex", (
            # Pre-intro cinema pad & riser (0.0 -> 5.1s)
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.88,apad=whole_dur=30.0[pre];"
            # HERO: Vibrant orchestral trailer score (5.0 -> 30.0s, front & center!)
            "[1:a]aresample=48000,aformat=channel_layouts=stereo,"
            "afade=t=in:st=0:d=0.18,afade=t=out:st=24.1:d=0.9,volume=1.12,adelay=5000|5000,apad=whole_dur=30.0[bgm];"
            # Heavy mythic iron strikes synced to exact musical downbeats (+5000ms offset)
            "[2:a]asplit=4[h0a][h1a][h2a][h3a];"
            "[h0a]volume=0.42,adelay=5000|5000,apad=whole_dur=30.0[h0];"
            "[h1a]volume=0.42,adelay=10250|10250,apad=whole_dur=30.0[h1];"
            "[h2a]volume=0.46,adelay=14050|14050,apad=whole_dur=30.0[h2];"
            "[h3a]volume=0.58,adelay=26720|26720,apad=whole_dur=30.0[h3];"
            # Subtle distant arena battle & victory cries tucked gracefully behind the vibrant score
            "[3:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=220,lowpass=f=3800,aecho=0.8:0.75:55|115:0.32|0.18,volume=0.46,adelay=16950|16950,apad=whole_dur=30.0[c1];"
            "[4:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=220,lowpass=f=3800,aecho=0.8:0.75:55|115:0.32|0.18,volume=0.44,adelay=18800|18800,apad=whole_dur=30.0[c2];"
            "[5:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=200,lowpass=f=3800,aecho=0.8:0.75:60|125:0.36|0.20,volume=0.50,adelay=22220|22260,apad=whole_dur=30.0[v1];"
            "[6:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=240,lowpass=f=4000,aecho=0.8:0.75:60|125:0.36|0.20,volume=0.45,adelay=22380|22340,apad=whole_dur=30.0[v2];"
            "[7:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=200,lowpass=f=3800,aecho=0.8:0.75:60|125:0.36|0.20,volume=0.48,adelay=23050|23050,apad=whole_dur=30.0[v3];"
            "[pre][bgm][h0][h1][h2][h3][c1][c2][v1][v2][v3]amix=inputs=11:duration=first:normalize=0,alimiter=limit=0.95[aout]"
        ),
        "-map", "[aout]",
        "-t", "30.0",
        str(out_wav),
    ]
    subprocess.run(cmd, check=True)


def mix_audio_short(out_wav: Path) -> None:
    """Builds the 6.5s punchy AAA studio daily intro audio: Cinematic Logo + 1 heavy real forged-iron strike!"""
    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", "0.35", "-t", "7.3", "-i", str(FORGE_AUD / "cinematic_logo.ogg"),  # 0: sleek AAA cinema logo music
        "-i", str(FORGE_AUD / "sfx_real_hammer.wav"),                             # 1: real heavy forged-iron hit
        "-filter_complex", (
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,atempo=1.10,"
            "afade=t=in:st=0:d=0.12,afade=t=out:st=5.85:d=0.65,volume=1.10[bgm];"
            "[1:a]volume=0.45,adelay=1920|1920,apad=whole_dur=6.5[h1];"
            "[bgm][h1]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]"
        ),
        "-map", "[aout]",
        "-t", "6.5",
        str(out_wav),
    ]
    subprocess.run(cmd, check=True)


def render_long_video(assets: Dict[str, Image.Image], audio_wav: Path, out_mp4: Path) -> None:
    dur = 30.0
    pre = 5.0
    total_frames = int(round(dur * FPS))
    vig = make_vignette()
    sparks = make_spark_pool(seed=2026, count=95)
    f_phrase = load_font(FONT_SERIF, 42)
    f_sub = load_font(FONT_BOLD, 24)
    f_pre_small = load_font(FONT_BOLD, 18)
    f_pre_name = load_font(FONT_SERIF, 62)
    f_pre_quote = load_font(
        [
            "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
            *FONT_SERIF,
        ],
        38,
    )

    # Impact beat timestamps (5.0s pre-intro offset + exact Dramatic Trailer orchestral hits!)
    impacts = [5.00, 10.25, 14.05, 17.00, 19.80, 22.25, 26.75]

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(audio_wav),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "192k",
        "-t", f"{dur:.2f}",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    try:
        for fi in range(total_frames):
            t = fi / FPS

            # PRE-INTRO STUDIO CARDS (0.0s - 5.0s): "UMA PRODUÇÃO DE / FABIO LASALVIA" -> Manifesto
            if t < pre:
                frame = Image.new("RGBA", (W, H), (4, 6, 12, 255))
                draw_studio_preintro(frame, t, f_pre_small, f_pre_name, f_pre_quote)
                d_pre = ImageDraw.Draw(frame, "RGBA")
                draw_embers(d_pre, sparks, t, intensity=0.22, burst_t=-1.0)
                d_pre.line((32, 18, W - 32, 18), fill=(245, 199, 98, 70), width=1)
                d_pre.line((32, H - 18, W - 32, H - 18), fill=(245, 199, 98, 70), width=1)
                if t < 0.25:
                    frame.alpha_composite(Image.new("RGBA", (W, H), (4, 6, 12, int(255 * (1.0 - t / 0.25)))))
                proc.stdin.write(frame.convert("RGB").tobytes())
                continue

            # MAIN FORGE OPENING (5.0s - 30.0s, local mt = t - 5.0 in [0..25])
            mt = t - pre
            sx, sy = 0.0, 0.0
            flash_a = 0.0
            burst_t = -1.0
            for imp in impacts:
                dt = t - imp
                if 0.0 <= dt < 0.35:
                    mag = (1.0 - dt / 0.35) ** 2 * (14.0 if imp in (14.05, 26.75) else 8.5)
                    sx += math.sin(fi * 2.7 + imp) * mag
                    sy += math.cos(fi * 3.1 + imp) * mag * 0.75
                if 0.0 <= dt < 0.24:
                    flash_a = max(flash_a, ((1.0 - dt / 0.24) ** 2.4) * (0.58 if imp in (14.05, 26.75) else 0.38))
                if 0.0 <= dt < 0.65:
                    burst_t = dt

            ember_lvl = 0.65
            sweep_frac = -1.0

            if mt < 3.2:
                p = mt / 3.2
                base = sample_camera(assets["logo"], zoom=1.10 - 0.09 * ease_out_cubic(p), shake_x=sx, shake_y=sy)
                sweep_frac = (mt - 0.45) / 1.40
                ember_lvl = 0.60 + 0.35 * ease_out_cubic(p)
            elif mt < 5.25:
                p = (mt - 3.2) / 2.05
                base = sample_camera(assets["forja1"], zoom=1.02 + 0.12 * p, pan_x=-18 + 26 * p, pan_y=12 - 16 * p, shake_x=sx, shake_y=sy)
                if mt < 3.55:
                    base = Image.blend(sample_camera(assets["logo"], zoom=1.01), base, ease_in_out((mt - 3.2) / 0.35))
                ember_lvl = 1.05
            elif mt < 7.15:
                p = (mt - 5.25) / 1.90
                base = sample_camera(assets["map"], zoom=1.08 + 0.12 * p, pan_x=-35 + 70 * p, pan_y=-10 + 18 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 0.75
            elif mt < 9.05:
                p = (mt - 7.15) / 1.90
                c1 = sample_camera(assets["castle1"], zoom=1.04 + 0.08 * p, shake_x=sx, shake_y=sy)
                c2 = sample_camera(assets["castle2"], zoom=1.06 + 0.08 * p, shake_x=sx, shake_y=sy)
                base = Image.blend(c1, c2, ease_in_out(clamp((p - 0.22) / 0.55)))
                ember_lvl = 0.85
            elif mt < 10.75:
                p = (mt - 9.05) / 1.70
                base = sample_camera(assets["forja2"], zoom=1.15 - 0.11 * ease_out_cubic(p), pan_y=8 - 10 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 1.30
            elif mt < 12.00:
                p = (mt - 10.75) / 1.25
                base = sample_camera(assets["combat1"], zoom=1.04 + 0.12 * p, pan_x=18 - 32 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 0.90
            elif mt < 13.65:
                p = (mt - 12.00) / 1.65
                base = sample_camera(assets["combat2"], zoom=1.06 + 0.14 * p, pan_x=-20 + 36 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 1.15
            elif mt < 14.80:
                p = (mt - 13.65) / 1.15
                base = sample_camera(assets["castle4"], zoom=1.03 + 0.11 * p, pan_y=12 - 18 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 1.05
            elif mt < 17.25:
                p = (mt - 14.80) / 2.45
                base = sample_camera(assets["forja3"], zoom=1.14 - 0.10 * ease_out_cubic(p), shake_x=sx, shake_y=sy)
                sweep_frac = (mt - 15.10) / 1.45
                ember_lvl = 1.20
            elif mt < 19.65:
                p = (mt - 17.25) / 2.40
                base = sample_camera(assets["forja4"], zoom=1.12 - 0.10 * p, pan_y=14 - 22 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 1.15
            elif mt < 21.75:
                p = (mt - 19.65) / 2.10
                base = sample_camera(assets["forja2"], zoom=1.02 + 0.16 * ease_in_out(p), pan_y=-4 + 8 * p, shake_x=sx, shake_y=sy)
                ember_lvl = 1.35
            else:
                p = (mt - 21.75) / 3.25
                base = sample_camera(assets["logo"], zoom=1.11 - 0.11 * ease_out_cubic(p), shake_x=sx, shake_y=sy)
                sweep_frac = (mt - 22.05) / 1.65
                ember_lvl = 0.95 * clamp((dur - t) / 0.7)

            frame = base.convert("RGBA")
            frame.alpha_composite(vig)

            if 0.0 <= sweep_frac <= 1.0:
                draw_light_sweep(frame, sweep_frac, alpha_max=84)

            draw = ImageDraw.Draw(frame, "RGBA")
            draw.line((32, 18, W - 32, 18), fill=(245, 199, 98, 92), width=1)
            draw.line((32, H - 18, W - 32, H - 18), fill=(245, 199, 98, 92), width=1)

            if 12.00 <= mt < 12.65:
                sp = (mt - 12.00) / 0.65
                sa = int(235 * (1.0 - sp) ** 1.5)
                draw.line((180, 560, 1100, 140), fill=(254, 240, 138, sa), width=max(2, int(14 * (1.0 - sp))))
                draw.line((210, 580, 1080, 160), fill=(56, 189, 248, int(sa * 0.7)), width=max(1, int(6 * (1.0 - sp))))

            if 5.25 <= mt <= 8.95:
                draw_kinetic_phrase(draw, "DESPERTE O CONHECIMENTO.", mt - 5.25, 3.70, f_phrase, y_pos=592)
            elif 9.10 <= mt <= 14.65:
                draw_kinetic_phrase(draw, "SUPERE CADA DESAFIO.", mt - 9.10, 5.55, f_phrase, y_pos=592)
            elif 14.85 <= mt <= 19.60:
                draw_kinetic_phrase(draw, "CONQUISTE OS REINOS.", mt - 14.85, 4.75, f_phrase, y_pos=592)
            elif 21.85 <= mt <= 24.70:
                draw_kinetic_phrase(draw, "✦ FORJE O SEU TÍTULO DE MESTRE. ✦", mt - 21.85, 2.85, f_sub, y_pos=636, subtitle_mode=True)

            draw_embers(draw, sparks, t, intensity=ember_lvl, burst_t=burst_t)

            if flash_a > 0.01:
                frame.alpha_composite(Image.new("RGBA", (W, H), (255, 244, 200, int(255 * flash_a))))
            if t > dur - 0.55:
                fa = int(255 * clamp((t - (dur - 0.55)) / 0.55))
                frame.alpha_composite(Image.new("RGBA", (W, H), (5, 7, 12, fa)))

            proc.stdin.write(frame.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        if proc.wait() != 0:
            raise RuntimeError(f"Long intro encode failed:\n{err[-1200:]}")


def render_short_video(assets: Dict[str, Image.Image], audio_wav: Path, out_mp4: Path) -> None:
    dur = 6.5
    total_frames = int(round(dur * FPS))
    vig = make_vignette()
    sparks = make_spark_pool(seed=909, count=85)
    f_sub = load_font(FONT_BOLD, 24)
    f_sig = load_font(FONT_BOLD, 14)

    cmd = [
        "ffmpeg", "-y", "-v", "error",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(audio_wav),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "192k",
        "-t", f"{dur:.2f}",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None

    try:
        for fi in range(total_frames):
            t = fi / FPS
            sx, sy = 0.0, 0.0
            flash_a = 0.0
            burst_t = -1.0

            for imp in (0.40, 1.95, 5.75):
                dt = t - imp
                if 0.0 <= dt < 0.30:
                    mag = (1.0 - dt / 0.30) ** 2 * (12.0 if imp == 1.95 else 7.0)
                    sx += math.sin(fi * 2.9 + imp) * mag
                    sy += math.cos(fi * 3.2 + imp) * mag * 0.75
                if 0.0 <= dt < 0.22:
                    flash_a = max(flash_a, ((1.0 - dt / 0.22) ** 2.4) * (0.54 if imp == 1.95 else 0.32))
                if 0.0 <= dt < 0.65:
                    burst_t = dt

            sweep_frac = -1.0
            if t < 1.95:
                p = t / 1.95
                base = sample_camera(assets["forja2"], zoom=1.15 - 0.11 * ease_out_cubic(p), shake_x=sx, shake_y=sy)
                ember_lvl = 1.25
            else:
                p = (t - 1.95) / 4.55
                base = sample_camera(assets["logo"], zoom=1.10 - 0.10 * ease_out_cubic(p), shake_x=sx, shake_y=sy)
                sweep_frac = (t - 2.35) / 1.85
                ember_lvl = 0.90 * clamp((dur - t) / 0.65)

            frame = base.convert("RGBA")
            frame.alpha_composite(vig)
            if 0.0 <= sweep_frac <= 1.0:
                draw_light_sweep(frame, sweep_frac, alpha_max=88)

            draw = ImageDraw.Draw(frame, "RGBA")
            draw.line((32, 18, W - 32, 18), fill=(245, 199, 98, 92), width=1)
            draw.line((32, H - 18, W - 32, H - 18), fill=(245, 199, 98, 92), width=1)

            # Discreet studio credit at top during Logo reveal (keeps Short Intro ultra-fast at 6.5s)
            if 2.10 <= t <= 6.10:
                sa = clamp(ease_out_cubic((t - 2.10) / 0.35) * clamp((6.10 - t) / 0.35))
                sig = "UMA PRODUÇÃO DE FABIO LASALVIA"
                bb = draw.textbbox((0, 0), sig, font=f_sig)
                draw.text(((W - (bb[2] - bb[0])) / 2.0, 30), sig, font=f_sig, fill=(217, 181, 108, int(205 * sa)))
                draw_kinetic_phrase(draw, "✦ FORJE O SEU TÍTULO DE MESTRE. ✦", t - 2.10, 4.00, f_sub, y_pos=636, subtitle_mode=True)

            draw_embers(draw, sparks, t, intensity=ember_lvl, burst_t=burst_t)

            if flash_a > 0.01:
                frame.alpha_composite(Image.new("RGBA", (W, H), (255, 244, 200, int(255 * flash_a))))
            if t < 0.18:
                frame.alpha_composite(Image.new("RGBA", (W, H), (5, 7, 12, int(255 * (1.0 - t / 0.18)))))
            elif t > dur - 0.45:
                frame.alpha_composite(Image.new("RGBA", (W, H), (5, 7, 12, int(255 * clamp((t - (dur - 0.45)) / 0.45)))))

            proc.stdin.write(frame.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        if proc.wait() != 0:
            raise RuntimeError(f"Short intro encode failed:\n{err[-1200:]}")


def main() -> None:
    print("1/4 Carregando Logo Oficial (Coruja), cenas da Forja e cenas reais do jogo...")
    assets = {
        "logo": load_cover(FORGE_DIR / "logo_coruja.jpg", 1.15),
        "forja1": load_cover(FORGE_DIR / "forja_01_ouro.jpg", 1.18),
        "forja2": load_cover(FORGE_DIR / "forja_02_bigorna.jpg", 1.18),
        "forja3": load_cover(FORGE_DIR / "forja_03_gemas.jpg", 1.16),
        "forja4": load_cover(FORGE_DIR / "forja_04_climax.jpg", 1.18),
        "map": load_cover(EMPIRES_DIR / "archipelago_map.webp", 1.22),
        "castle1": make_castle_composite(EMPIRES_DIR / "castle_era1.webp", EMPIRES_DIR / "arena_fundamentos.webp", (245, 158, 11)),
        "castle2": make_castle_composite(EMPIRES_DIR / "castle_era2.webp", EMPIRES_DIR / "arena_modelos.webp", (56, 189, 248)),
        "castle4": make_castle_composite(EMPIRES_DIR / "castle_era4.webp", EMPIRES_DIR / "arena_cloud_mlops.webp", (251, 191, 36)),
        "combat1": make_arena_composite(EMPIRES_DIR / "arena_rag_embasamento.webp", EMPIRES_DIR / "boss_q10.webp"),
        "combat2": make_arena_composite(EMPIRES_DIR / "arena_agentes.webp", EMPIRES_DIR / "boss_q4.webp", EMPIRES_DIR / "ally_paladin.webp"),
    }

    OUT_LONG.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        wav_long = tmp / "long_mix.wav"
        wav_short = tmp / "short_mix.wav"

        print("2/4 Mixando trilha orquestral vibrante, pré-introdução de estúdio e ferro real...")
        mix_audio_long(wav_long)
        mix_audio_short(wav_short)

        print("3/4 Renderizando Abertura Completa (30.0s · Opção 4 Fabio Lasalvia · 1280x720 · 30fps)...")
        render_long_video(assets, wav_long, OUT_LONG)

        print("4/4 Renderizando Abertura Curta (6.5s · 1280x720 · 30fps)...")
        render_short_video(assets, wav_short, OUT_SHORT)

    print(f"OK! Abertura Completa: {OUT_LONG} ({OUT_LONG.stat().st_size/1024/1024:.2f} MB)")
    print(f"OK! Abertura Curta: {OUT_SHORT} ({OUT_SHORT.stat().st_size/1024/1024:.2f} MB)")


if __name__ == "__main__":
    main()
