#!/usr/bin/env python3
"""
CertLegend — Novo Trailer Oficial de Divulgação (HD 1280x720, 30fps, H.264 + AAC 192k)

Combina:
  - Assinatura de estúdio ("UMA PRODUÇÃO DE FABIO LASALVIA")
  - Melhores cenas cinematográficas 3D Veo (0–27.5s: Portal -> Chefe Dragão + Cidadela -> Portais de Equipe)
  - Mosaico animado HD dos 4 Grandes Reinos (AWS, Microsoft Azure, Google Cloud e Anthropic Claude · 17 trilhas)
  - Montagem explosiva da Forja + Chefes + Cidadela Era IV sincronizada com batidas de bigorna
  - Gran Finale com o Brasão Oficial da Coruja CERTLEGEND + https://certlegend.com.br
  - Nova Trilha Sonora Orquestral Épica (Rafael Krux Dramatic Trailer + Cinematic Logo + Bigorna Real)
  - Narração PT-BR em estúdio (ElevenLabs eleven_flash_v2_5 · Marcelo · Master Cinema Quente)
"""
from __future__ import annotations

import json
import math
import os
import random
import subprocess
import tempfile
import urllib.request
from pathlib import Path
from typing import Dict, List, Tuple

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
VEO_SRC = ROOT / "media_inputs" / "gemini_generated_video_0fe96de3.mp4"
FORGE_DIR = ROOT / "media_inputs" / "forge"
FORGE_AUD = FORGE_DIR / "audio"
EMPIRES_DIR = ROOT / "public" / "assets" / "empires"
WORK_DIR = ROOT / "media_inputs" / "trailer_v2"
OUT_MP4 = ROOT / "artifacts" / "video" / "trailer_oficial.mp4"
QA_GRID = Path("/tmp/qa_trailer_certlegend.jpg")

W, H = 1280, 720
FPS = 30

VOICE_ID = "DteIEjMXUS22aWAXO1zG"  # Marcelo - Deep & Immersive Narrator (PT-BR)
MODEL_ID = "eleven_flash_v2_5"

FONT_SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]

# 5 punchy cinematic narration lines (cached in media_inputs/trailer_v2/)
VO_LINES = [
    (
        "vo_01_portal",
        "Esqueça as apostilas cansativas. Chegou a hora de transformar o estudo para certificações em uma jornada épica.",
    ),
    (
        "vo_02_battle",
        "Enfrente chefes inspirados em exames reais, treine no Modo Prova Real cronometrado e conte com o Tutor de Inteligência Artificial Mestre Orion a cada questão.",
    ),
    (
        "vo_03_clouds",
        "São dezessete trilhas oficiais em A W S, Microsoft Azure, Google Cloud e Anthropic Claude. Desafie amigos em duelos, participe de Raids em equipe e revise no Modo Podcast.",
    ),
    (
        "vo_04_forge",
        "Evolua sua cidadela, domine cada arquitetura e forje seu diferencial na nuvem.",
    ),
    (
        "vo_05_finale",
        "CertLegend. Forje o seu título de mestre. Acesse agora em certlegend ponto com ponto bê érre.",
    ),
]


def load_font(candidates: List[str], size: int) -> ImageFont.FreeTypeFont:
    for p in candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if v < lo else (hi if v > hi else v)


def ease_out(t: float) -> float:
    t = clamp(t)
    return 1.0 - (1.0 - t) ** 3


def ease_in_out(t: float) -> float:
    t = clamp(t)
    return t * t * (3.0 - 2.0 * t)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def synthesize_vo_lines() -> Dict[str, Tuple[Path, float]]:
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    results: Dict[str, Tuple[Path, float]] = {}

    for seg_id, text in VO_LINES:
        raw_mp3 = WORK_DIR / f"{seg_id}_raw.mp3"
        master_wav = WORK_DIR / f"{seg_id}_master.wav"
        if not raw_mp3.exists() or raw_mp3.stat().st_size < 4000:
            if not api_key:
                raise RuntimeError("ELEVENLABS_API_KEY missing in environment")
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128"
            payload = json.dumps({
                "text": text,
                "model_id": MODEL_ID,
                "language_code": "pt",
                "voice_settings": {
                    "stability": 0.42,
                    "similarity_boost": 0.85,
                    "style": 0.42,
                    "use_speaker_boost": True,
                },
            }).encode("utf-8")
            req = urllib.request.Request(
                url,
                data=payload,
                headers={
                    "xi-api-key": api_key,
                    "Content-Type": "application/json",
                    "Accept": "audio/mpeg",
                },
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=45) as resp:
                raw_mp3.write_bytes(resp.read())
            print(f"  🎙️ Synthesized {seg_id} ({len(text)} chars, {raw_mp3.stat().st_size:,} bytes)")

        # Cinema Warm Trailer Voice Master (tight 1.18x action-trailer pace + warm gravity + crisp air)
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_mp3),
                "-af",
                "atempo=1.18,"
                "highpass=f=70,"
                "equalizer=f=135:width_type=o:width=1.2:g=3.2,"
                "equalizer=f=340:width_type=o:width=1.0:g=-2.0,"
                "equalizer=f=3200:width_type=o:width=1.1:g=2.4,"
                "acompressor=threshold=-16dB:ratio=3.2:attack=8:release=110:makeup=2.5,"
                "loudnorm=I=-15:TP=-1.5:LRA=7",
                "-ar", "48000", "-ac", "2", str(master_wav),
            ],
            check=True,
        )
        dur = probe_duration(master_wav)
        results[seg_id] = (master_wav, dur)
        print(f"  ✅ Mastered {seg_id}: {dur:.2f}s")

    return results


def extract_veo_frames(dst_dir: Path, start_s: float, dur_s: float, fps: int = FPS) -> List[Path]:
    dst_dir.mkdir(parents=True, exist_ok=True)
    for f in dst_dir.glob("*.jpg"):
        f.unlink()
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{start_s:.3f}", "-t", f"{dur_s:.3f}",
            "-i", str(VEO_SRC),
            "-vf", f"fps={fps},scale={W}:{H}:flags=lanczos",
            "-q:v", "2",
            str(dst_dir / "f_%05d.jpg"),
        ],
        check=True,
    )
    return sorted(dst_dir.glob("f_*.jpg"))


def load_cover(path: Path, scale_extra: float = 1.15) -> Image.Image:
    im = Image.open(path).convert("RGB")
    tw, th = int(W * scale_extra), int(H * scale_extra)
    iw, ih = im.size
    ratio = max(tw / iw, th / ih)
    return im.resize((int(round(iw * ratio)), int(round(ih * ratio))), Image.Resampling.LANCZOS)


def sample_cam(
    img: Image.Image,
    zoom: float = 1.0,
    pan_x: float = 0.0,
    pan_y: float = 0.0,
    shake_x: float = 0.0,
    shake_y: float = 0.0,
    brightness: float = 1.0,
) -> Image.Image:
    iw, ih = img.size
    base = min(iw / W, ih / H)
    vw = (W * base) / max(0.5, zoom)
    vh = (H * base) / max(0.5, zoom)
    cx = iw * 0.5 + (pan_x + shake_x) * base
    cy = ih * 0.5 + (pan_y + shake_y) * base
    x0 = clamp(cx - vw * 0.5, 0.0, max(0.0, iw - vw))
    y0 = clamp(cy - vh * 0.5, 0.0, max(0.0, ih - vh))
    crop = img.crop((x0, y0, x0 + vw, y0 + vh)).resize((W, H), Image.Resampling.BILINEAR)
    if abs(brightness - 1.0) > 0.02:
        crop = ImageEnhance.Brightness(crop).enhance(brightness)
    return crop


def make_vignette() -> Image.Image:
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(vig, "RGBA")
    for y in range(88):
        a = int(185 * ((1.0 - y / 88.0) ** 1.55))
        d.line((0, y, W, y), fill=(5, 7, 13, a))
    for y in range(195):
        a = int(244 * ((y / 194.0) ** 1.32))
        d.line((0, H - 195 + y, W, H - 195 + y), fill=(5, 7, 13, a))
    return vig


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    y: int,
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int, int],
    shadow_alpha: int = 225,
    cx: int = W // 2,
):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    x = int(cx - tw / 2)
    if shadow_alpha > 0:
        draw.text((x + 2, y + 3), text, font=font, fill=(0, 0, 0, shadow_alpha))
    draw.text((x, y), text, font=font, fill=fill)


def draw_pill(
    draw: ImageDraw.ImageDraw,
    text: str,
    cx: int,
    cy: int,
    font: ImageFont.FreeTypeFont,
    bg: Tuple[int, int, int, int],
    border: Tuple[int, int, int, int],
    fg: Tuple[int, int, int, int],
    px: int = 20,
    py: int = 8,
):
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x0, y0 = int(cx - tw / 2 - px), int(cy - th / 2 - py)
    x1, y1 = int(cx + tw / 2 + px), int(cy + th / 2 + py)
    draw.rounded_rectangle((x0, y0, x1, y1), radius=999, fill=bg, outline=border, width=2)
    draw.text((int(cx - tw / 2), int(cy - th / 2 - bbox[1] * 0.65)), text, font=font, fill=fg)


def draw_lower_third(
    overlay: Image.Image,
    tag: str,
    headline: str,
    sub: str,
    alpha: float,
    fonts: Dict[str, ImageFont.FreeTypeFont],
    y_shift: float = 0.0,
):
    if alpha <= 0.01:
        return
    a = clamp(alpha)
    d = ImageDraw.Draw(overlay, "RGBA")
    base_y = int(H - 134 + y_shift)
    draw_pill(
        d, tag, W // 2, base_y,
        fonts["tag"],
        (24, 16, 8, int(235 * a)),
        (245, 199, 98, int(245 * a)),
        (253, 230, 138, int(255 * a)),
        px=18, py=6,
    )
    draw_centered_text(
        d, headline, base_y + 24,
        fonts["head"],
        (255, 248, 224, int(255 * a)),
        shadow_alpha=int(240 * a),
    )
    draw_centered_text(
        d, sub, base_y + 68,
        fonts["sub"],
        (225, 206, 172, int(250 * a)),
        shadow_alpha=int(220 * a),
    )


def build_four_panel_showcase(
    panels: List[Tuple[str, str, str, Tuple[int, int, int], Image.Image]],
    banner_text: str,
    t_local: float,
    dur: float,
    fonts: Dict[str, ImageFont.FreeTypeFont],
) -> Image.Image:
    """Renders a sleek animated 4-column showcase with smooth reveal and Ken Burns drift."""
    frame = Image.new("RGB", (W, H), (8, 10, 16))
    cw = W // 4
    p_norm = clamp(t_local / max(0.1, dur))
    for idx, (vendor, count_lbl, codes, accent, src_im) in enumerate(panels):
        reveal = ease_out((t_local - idx * 0.22) / 0.45)
        zoom = 1.07 + 0.09 * p_norm
        pan_y = (idx % 2 * 2 - 1) * 16 * p_norm
        iw, ih = src_im.size
        aspect = cw / H
        vh = ih / zoom
        vw = vh * aspect
        if vw > iw:
            vw = iw / zoom
            vh = vw / aspect
        cx = iw * 0.5
        cy = ih * 0.5 + pan_y
        x0 = clamp(cx - vw * 0.5, 0, iw - vw)
        y0 = clamp(cy - vh * 0.5, 0, ih - vh)
        tile = src_im.crop((x0, y0, x0 + vw, y0 + vh)).resize((cw, H), Image.Resampling.BILINEAR)
        tile = ImageEnhance.Brightness(tile).enhance(0.76 * reveal + 0.14)
        frame.paste(tile, (idx * cw, 0))

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")
    for idx, (vendor, count_lbl, codes, accent, _) in enumerate(panels):
        reveal = ease_out((t_local - idx * 0.22) / 0.45)
        x0 = idx * cw
        cx = x0 + cw // 2
        if idx > 0:
            d.line((x0, 0, x0, H), fill=(245, 199, 98, int(195 * reveal)), width=3)
        card_y = int(112 + (1.0 - reveal) * 26)
        d.rounded_rectangle(
            (x0 + 14, card_y, x0 + cw - 14, card_y + 132),
            radius=14,
            fill=(12, 10, 8, int(222 * reveal)),
            outline=(*accent, int(245 * reveal)),
            width=3,
        )
        draw_pill(
            d, count_lbl, cx, card_y + 28, fonts["mini"],
            (*accent, int(238 * reveal)), (255, 255, 255, int(165 * reveal)),
            (12, 10, 8, int(255 * reveal)), px=14, py=4,
        )
        draw_centered_text(d, vendor, card_y + 52, fonts["vendor"], (255, 248, 226, int(255 * reveal)), cx=cx)
        draw_centered_text(d, codes, card_y + 92, fonts["tiny"], (*accent, int(248 * reveal)), shadow_alpha=180, cx=cx)

    top_a = ease_out(t_local / 0.40)
    draw_pill(
        d, banner_text,
        W // 2, 52, fonts["tag"],
        (20, 14, 8, int(238 * top_a)), (245, 199, 98, int(245 * top_a)),
        (254, 240, 138, int(255 * top_a)), px=24, py=8,
    )
    return Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")


def main() -> None:
    print("🎬 Building NEW CertLegend Official Trailer v2 (HD 1280x720 · 30fps · Tight Action Pace)...")
    vo = synthesize_vo_lines()

    t1_start = 2.60
    vo1_start = 2.90
    t2_start = max(10.00, vo1_start + vo["vo_01_portal"][1] + 0.55)
    vo2_start = t2_start + 0.30
    t3_start = max(t2_start + 8.00, vo2_start + vo["vo_02_battle"][1] + 0.55)
    vo3_start = t3_start + 0.30
    t3_mosaic = t3_start + 3.60
    t4_start = max(t3_mosaic + 5.80, vo3_start + vo["vo_03_clouds"][1] + 0.55)
    t3_modes = (t3_mosaic + t4_start) * 0.52
    vo4_start = t4_start + 0.30
    t5_start = max(t4_start + 4.80, vo4_start + vo["vo_04_forge"][1] + 0.45)
    vo5_start = t5_start + 0.40
    total_dur = max(t5_start + 6.40, vo5_start + vo["vo_05_finale"][1] + 1.20)
    total_frames = int(round(total_dur * FPS))

    print(
        f"⏱️ Timeline: PreIntro 0..{t1_start:.2f} | Act1 {t1_start:.2f}..{t2_start:.2f} | "
        f"Act2 {t2_start:.2f}..{t3_start:.2f} | Act3 {t3_start:.2f}..{t4_start:.2f} (mosaic@{t3_mosaic:.2f}, modes@{t3_modes:.2f}) | "
        f"Act4 {t4_start:.2f}..{t5_start:.2f} | Finale {t5_start:.2f}..{total_dur:.2f} ({total_frames} frames)"
    )

    with tempfile.TemporaryDirectory(prefix="cl_trailer_") as td:
        tmp = Path(td)
        veo_a1 = extract_veo_frames(tmp / "a1", 0.4, min(9.8, (t2_start - t1_start) + 0.4))
        veo_a2 = extract_veo_frames(tmp / "a2", 10.4, min(9.4, (t3_start - t2_start) + 0.4))
        veo_a3 = extract_veo_frames(tmp / "a3", 20.4, (t3_mosaic - t3_start) + 0.6)

        imgs = {
            "aws": load_cover(EMPIRES_DIR / "archipelago_aws.webp", 1.15),
            "azure": load_cover(EMPIRES_DIR / "archipelago_azure.webp", 1.15),
            "gcp": load_cover(EMPIRES_DIR / "archipelago_map.webp", 1.15),
            "claude": load_cover(EMPIRES_DIR / "archipelago_ccao.webp", 1.15),
            "arena_aws": load_cover(EMPIRES_DIR / "arena_aws_saa.webp", 1.15),
            "arena_az": load_cover(EMPIRES_DIR / "arena_az_900.webp", 1.15),
            "arena_mcp": load_cover(EMPIRES_DIR / "arena_ccar_mcp.webp", 1.15),
            "orion": load_cover(EMPIRES_DIR / "mestre_orion.webp", 1.15),
            "forja_bigorna": load_cover(FORGE_DIR / "forja_02_bigorna.jpg", 1.18),
            "forja_gemas": load_cover(FORGE_DIR / "forja_03_gemas.jpg", 1.18),
            "boss_aws": load_cover(EMPIRES_DIR / "boss_aws_saa.webp", 1.16),
            "boss_az": load_cover(EMPIRES_DIR / "boss_az_900.webp", 1.16),
            "castle4": load_cover(EMPIRES_DIR / "castle_era4.webp", 1.16),
        }
        logo_raw = Image.open(FORGE_DIR / "logo_coruja.jpg").convert("RGB")

        fonts = {
            "studio_top": load_font(FONT_BOLD, 17),
            "studio_name": load_font(FONT_SERIF, 58),
            "studio_sub": load_font(FONT_BOLD, 20),
            "tag": load_font(FONT_BOLD, 16),
            "head": load_font(FONT_SERIF, 36),
            "sub": load_font(FONT_BOLD, 18),
            "vendor": load_font(FONT_SERIF, 24),
            "mini": load_font(FONT_BOLD, 13),
            "tiny": load_font(FONT_BOLD, 11),
            "url": load_font(FONT_BOLD, 24),
            "finale_sub": load_font(FONT_BOLD, 21),
            "chip": load_font(FONT_BOLD, 15),
        }
        vignette = make_vignette()

        rng = random.Random(2026)
        embers = [
            (
                rng.uniform(0, W),
                rng.uniform(0, H),
                rng.uniform(-22, 22),
                rng.uniform(-68, -22),
                rng.uniform(1.6, 4.4),
                rng.uniform(0, 6.28),
            )
            for _ in range(75)
        ]

        # 1. Master Audio Mix
        audio_mix = tmp / "trailer_audio_master.wav"
        vo_track = tmp / "vo_combined.wav"
        vo_inputs = [
            ("vo_01_portal", vo1_start),
            ("vo_02_battle", vo2_start),
            ("vo_03_clouds", vo3_start),
            ("vo_04_forge", vo4_start),
            ("vo_05_finale", vo5_start),
        ]
        cmd_vo = ["ffmpeg", "-y", "-v", "error"]
        f_vo = []
        mix_labels = []
        for idx, (k, start_sec) in enumerate(vo_inputs):
            cmd_vo += ["-i", str(vo[k][0])]
            ms = int(round(start_sec * 1000))
            f_vo.append(f"[{idx}:a]adelay={ms}|{ms},apad=whole_dur={total_dur:.3f}[v{idx}]")
            mix_labels.append(f"[v{idx}]")
        f_vo.append(
            f"{''.join(mix_labels)}amix=inputs={len(vo_inputs)}:duration=longest:normalize=0,"
            f"atrim=0:{total_dur:.3f},volume=1.34[vout]"
        )
        cmd_vo += ["-filter_complex", ";".join(f_vo), "-map", "[vout]", "-ar", "48000", "-ac", "2", str(vo_track)]
        subprocess.run(cmd_vo, check=True)

        hammer1_ms = int(round(t1_start * 1000))
        hammer2_ms = int(round(t3_mosaic * 1000))
        hammer3_ms = int(round(t4_start * 1000))
        hammer4_ms = int(round((t4_start + 1.55) * 1000))
        hammer5_ms = int(round(t5_start * 1000))
        logo_ms = int(round((t5_start - 0.35) * 1000))

        bgm_dur = max(10.0, t5_start + 1.6)
        fade_out_bgm = max(1.0, bgm_dur - 2.2)

        fc_audio = ";".join([
            "[0:a]asplit=2[vo_main][vo_sc]",
            f"[1:a]atrim=start=24.0:duration={bgm_dur:.3f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d=1.5,afade=t=out:st={fade_out_bgm:.3f}:d=2.2,"
            f"volume=0.72,apad=whole_dur={total_dur:.3f}[orch]",
            f"[2:a]atrim=0:3.5,afade=t=out:st=2.4:d=1.1,volume=0.52,apad=whole_dur={total_dur:.3f}[swell]",
            f"[3:a]atrim=0:7.4,afade=t=in:st=0:d=0.45,afade=t=out:st=5.6:d=1.7,"
            f"adelay={logo_ms}|{logo_ms},volume=0.84,apad=whole_dur={total_dur:.3f}[fin_logo]",
            "[4:a]asplit=5[h1][h2][h3][h4][h5]",
            f"[h1]adelay={hammer1_ms}|{hammer1_ms},volume=0.34,apad=whole_dur={total_dur:.3f}[hm1]",
            f"[h2]adelay={hammer2_ms}|{hammer2_ms},volume=0.28,apad=whole_dur={total_dur:.3f}[hm2]",
            f"[h3]adelay={hammer3_ms}|{hammer3_ms},volume=0.40,apad=whole_dur={total_dur:.3f}[hm3]",
            f"[h4]adelay={hammer4_ms}|{hammer4_ms},volume=0.34,apad=whole_dur={total_dur:.3f}[hm4]",
            f"[h5]adelay={hammer5_ms}|{hammer5_ms},volume=0.52,apad=whole_dur={total_dur:.3f}[hm5]",
            "[orch][swell][fin_logo][hm1][hm2][hm3][hm4][hm5]"
            f"amix=inputs=8:duration=longest:normalize=0,atrim=0:{total_dur:.3f}[bed_raw]",
            "[bed_raw][vo_sc]sidechaincompress=threshold=0.025:ratio=3.6:attack=25:release=340:makeup=1.0[bed_duck]",
            "[bed_duck][vo_main]amix=inputs=2:duration=longest:normalize=0,"
            f"atrim=0:{total_dur:.3f},afade=t=out:st={total_dur - 1.0:.3f}:d=1.0,"
            "loudnorm=I=-14.5:TP=-1.2:LRA=8[aout]",
        ])
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-i", str(vo_track),
                "-i", str(FORGE_AUD / "dramatic_trailer.ogg"),
                "-i", str(FORGE_AUD / "sfx_preintro_swell.wav"),
                "-i", str(FORGE_AUD / "cinematic_logo.ogg"),
                "-i", str(FORGE_AUD / "sfx_real_hammer.wav"),
                "-filter_complex", fc_audio,
                "-map", "[aout]", "-ar", "48000", "-ac", "2", str(audio_mix),
            ],
            check=True,
        )
        print(f"  🎵 Mastered orchestral + VO soundtrack ({probe_duration(audio_mix):.2f}s)")

        OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
        enc = subprocess.Popen(
            [
                "ffmpeg", "-y", "-v", "error",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                "-i", str(audio_mix),
                "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                "-shortest", str(OUT_MP4),
            ],
            stdin=subprocess.PIPE,
        )

        veo_cache: Dict[str, Tuple[int, Image.Image]] = {}

        def get_veo(key: str, frames_list: List[Path], idx: int) -> Image.Image:
            i = max(0, min(len(frames_list) - 1, idx))
            if key in veo_cache and veo_cache[key][0] == i:
                return veo_cache[key][1]
            im = Image.open(frames_list[i]).convert("RGB")
            veo_cache[key] = (i, im)
            return im

        def add_embers(im: Image.Image, t: float, intensity: float = 1.0) -> Image.Image:
            if intensity <= 0.02:
                return im
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov, "RGBA")
            for x0, y0, vx, vy, r, ph in embers:
                x = (x0 + vx * t + math.sin(t * 2.1 + ph) * 14) % W
                y = (y0 + vy * t) % H
                twinkle = 0.55 + 0.45 * math.sin(t * 5.0 + ph)
                a = int(215 * twinkle * clamp(intensity))
                d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 214, 110, a))
            return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")

        def apply_flash(im: Image.Image, flash_amt: float) -> Image.Image:
            if flash_amt <= 0.01:
                return im
            gold = Image.new("RGB", (W, H), (255, 240, 195))
            return Image.blend(im, gold, clamp(flash_amt, 0.0, 0.82))

        cloud_panels = [
            ("AWS", "3 TRILHAS", "CLF-C02 · AIF-C01 · SAA-C03", (245, 158, 11), imgs["aws"]),
            ("AZURE", "2 TRILHAS", "AZ-900 · AI-900", (56, 189, 248), imgs["azure"]),
            ("GOOGLE CLOUD", "7 TRILHAS", "GAIL · CDL · ACE · PCA · PMLE · PDE", (52, 211, 153), imgs["gcp"]),
            ("CLAUDE AI", "5 TRILHAS", "CCAO-F · CCAR-F/P · CCDV-F/P", (234, 118, 72), imgs["claude"]),
        ]
        mode_panels = [
            ("MODO PODCAST", "TELA BLOQUEADA", "Aulas PT-BR em Sequência", (52, 211, 153), imgs["orion"]),
            ("DUELOS POR LINK", "DESAFIO DIRETO", "Mesmas Questões · WhatsApp", (244, 114, 182), imgs["arena_aws"]),
            ("RAIDS EM GUILDA", "CO-OP AO VIVO", "Derrote Mega-Chefes Juntos", (167, 139, 250), imgs["arena_mcp"]),
            ("RADAR 0-1000", "PLANO POR DATA", "Caderno de Erros SRS", (56, 189, 248), imgs["castle4"]),
        ]

        for fi in range(total_frames):
            t = fi / FPS
            flash = 0.0

            # ACT 0: Studio Pre-Intro ("UMA PRODUÇÃO DE FABIO LASALVIA")
            if t < t1_start:
                frame = Image.new("RGB", (W, H), (6, 8, 13))
                frame = add_embers(frame, t, 0.45 * ease_out(t / 0.8))
                a_in = ease_out(t / 0.60)
                a_out = 1.0 - ease_in_out((t - (t1_start - 0.50)) / 0.50)
                a = clamp(a_in * a_out)
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov, "RGBA")
                draw_centered_text(d, "✦  UMA PRODUÇÃO DE  ✦", H // 2 - 72, fonts["studio_top"], (214, 184, 118, int(235 * a)))
                draw_centered_text(d, "FABIO LASALVIA", H // 2 - 36, fonts["studio_name"], (253, 224, 128, int(255 * a)))
                hw = int(235 * ease_out((t - 0.30) / 0.85))
                d.line((W // 2 - hw, H // 2 + 38, W // 2 + hw, H // 2 + 38), fill=(245, 199, 98, int(210 * a)), width=2)
                draw_centered_text(d, "TRAILER OFICIAL · CERTLEGEND", H // 2 + 54, fonts["studio_sub"], (198, 180, 148, int(225 * a)))
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if t > t1_start - 0.22:
                    flash = (t - (t1_start - 0.22)) / 0.22 * 0.52

            # ACT 1: Veo 3D Portal Transformation
            elif t < t2_start:
                dt = t - t1_start
                dur = t2_start - t1_start
                v_idx = int((dt / max(0.1, dur)) * (len(veo_a1) - 1))
                frame = get_veo("a1", veo_a1, v_idx)
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lt_a = clamp(ease_out((dt - 0.25) / 0.45) * (1.0 - ease_in_out((dt - (dur - 0.55)) / 0.50)))
                draw_lower_third(
                    ov,
                    "✦ PORTAL DO CONHECIMENTO ✦",
                    "ESTUDE JOGANDO · DOMINE A NUVEM E A IA",
                    "Transforme sua preparação oficial em uma campanha épica",
                    lt_a, fonts, y_shift=(1.0 - ease_out(dt / 0.65)) * 16,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt < 0.30:
                    flash = (1.0 - dt / 0.30) * 0.52

            # ACT 2: Veo 3D Dragon Boss + Golden Citadel + Crisp Feature Chips
            elif t < t3_start:
                dt = t - t2_start
                dur = t3_start - t2_start
                v_idx = int((dt / max(0.1, dur)) * (len(veo_a2) - 1))
                frame = get_veo("a2", veo_a2, v_idx)
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov, "RGBA")
                chips = [
                    (0.4, "★ CHEFES DE PROVA", (251, 191, 36)),
                    (1.9, "◆ MODO PROVA REAL", (56, 189, 248)),
                    (3.4, "✦ TUTOR IA MESTRE ORION", (52, 211, 153)),
                ]
                for c_idx, (c_st, c_txt, c_col) in enumerate(chips):
                    ca = clamp(ease_out((dt - c_st) / 0.40) * (1.0 - ease_in_out((dt - (dur - 0.45)) / 0.45)))
                    if ca > 0.02:
                        cx = 235 + c_idx * 405
                        draw_pill(
                            d, c_txt, cx, 46, fonts["chip"],
                            (14, 12, 10, int(224 * ca)), (*c_col, int(240 * ca)),
                            (255, 248, 226, int(255 * ca)), px=16, py=6,
                        )
                lt_a = clamp(ease_out((dt - 0.25) / 0.45) * (1.0 - ease_in_out((dt - (dur - 0.55)) / 0.50)))
                draw_lower_third(
                    ov,
                    "★ BATALHA REAL PELO CONHECIMENTO ★",
                    "SIMULADO PROVA REAL · TUTOR IA AO VIVO",
                    "Questões bilíngues EN/PT · Caderno de Erros SRS · Plano por Data",
                    lt_a, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt < 0.24:
                    flash = (1.0 - dt / 0.24) * 0.32

            # ACT 3A: Veo 3D Twin Team Portals
            elif t < t3_mosaic:
                dt = t - t3_start
                dur = t3_mosaic - t3_start
                frame = get_veo("a3", veo_a3, int(dt * FPS))
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lt_a = clamp(ease_out((dt - 0.2) / 0.40) * (1.0 - ease_in_out((dt - (dur - 0.40)) / 0.40)))
                draw_lower_third(
                    ov,
                    "✦ QUATRO GRANDES REINOS DA NUVEM ✦",
                    "17 TRILHAS OFICIAIS EM UM SÓ LUGAR",
                    "AWS · Microsoft Azure · Google Cloud · Anthropic Claude",
                    lt_a, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt > dur - 0.20:
                    flash = (dt - (dur - 0.20)) / 0.20 * 0.50

            # ACT 3B-1: Animated 4-Cloud Realms Mosaic (AWS, Azure, GCP, Claude)
            elif t < t3_modes:
                dt = t - t3_mosaic
                dur = t3_modes - t3_mosaic
                frame = build_four_panel_showcase(
                    cloud_panels,
                    "✦ 17 CERTIFICAÇÕES OFICIAIS · 1.100+ CENÁRIOS BILÍNGUES EN/PT ✦",
                    dt, dur, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lt_a = clamp(ease_out((dt - 0.15) / 0.40) * (1.0 - ease_in_out((dt - (dur - 0.40)) / 0.40)))
                draw_lower_third(
                    ov,
                    "◆ 4 PROVEDORES LÍDERES DO MERCADO ◆",
                    "AWS · AZURE · GOOGLE CLOUD · CLAUDE",
                    "Mapas temáticos, chefes exclusivos e aulas em português",
                    lt_a, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt < 0.24:
                    flash = (1.0 - dt / 0.24) * 0.48
                if dt > dur - 0.18:
                    flash = max(flash, (dt - (dur - 0.18)) / 0.18 * 0.36)

            # ACT 3B-2: Dynamic Modes Showcase (Podcast, Duelos, Raids, Radar)
            elif t < t4_start:
                dt = t - t3_modes
                dur = t4_start - t3_modes
                frame = build_four_panel_showcase(
                    mode_panels,
                    "★ ESTUDE DO SEU JEITO · SOZINHO OU EM EQUIPE ★",
                    dt, dur, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lt_a = clamp(ease_out((dt - 0.15) / 0.40) * (1.0 - ease_in_out((dt - (dur - 0.40)) / 0.40)))
                draw_lower_third(
                    ov,
                    "✦ PODCAST · DUELOS · RAIDS · RADAR ✦",
                    "DESAFIE COLEGAS E ACELERE SUA APROVAÇÃO",
                    "Ranking ao vivo · Radar de Prontidão (0–1000) · Cartão LinkedIn HD",
                    lt_a, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt < 0.22:
                    flash = (1.0 - dt / 0.22) * 0.36

            # ACT 4: High-Energy Forge + Bosses + Citadel Climax Montage
            elif t < t5_start:
                dt = t - t4_start
                dur = t5_start - t4_start
                cuts = [
                    (0.0, 1.45, imgs["forja_bigorna"], 1.04, 1.15, -10, 8),
                    (1.45, 2.55, imgs["boss_aws"], 1.06, 1.14, 12, -6),
                    (2.55, 3.65, imgs["boss_az"], 1.06, 1.14, -12, 6),
                    (3.65, dur + 0.1, imgs["forja_gemas"], 1.04, 1.15, 0, -10),
                ]
                frame = None
                for cs, ce, cim, z0, z1, px, py in cuts:
                    if cs <= dt < ce:
                        p = clamp((dt - cs) / max(0.1, ce - cs))
                        shake = max(0.0, 1.0 - (dt - cs) / 0.22) * 7.0
                        sx = math.sin(dt * 95) * shake
                        sy = math.cos(dt * 83) * shake
                        frame = sample_cam(cim, zoom=z0 + (z1 - z0) * p, pan_x=px * p, pan_y=py * p, shake_x=sx, shake_y=sy, brightness=0.88)
                        if (dt - cs) < 0.18:
                            flash = (1.0 - (dt - cs) / 0.18) * 0.42
                        break
                if frame is None:
                    frame = sample_cam(imgs["castle4"], 1.10)
                frame = add_embers(frame, t, 1.0)
                frame = Image.alpha_composite(frame.convert("RGBA"), vignette).convert("RGB")
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                lt_a = clamp(ease_out((dt - 0.15) / 0.35) * (1.0 - ease_in_out((dt - (dur - 0.40)) / 0.40)))
                draw_lower_third(
                    ov,
                    "✦ FORJE SUA LENDA NA NUVEM ✦",
                    "EVOLUA SEU AVATAR · CONQUISTE SEU BRASÃO",
                    "100% Gratuito no Lançamento · Progresso Salvo na Nuvem",
                    lt_a, fonts,
                )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt > dur - 0.24:
                    flash = max(flash, (dt - (dur - 0.24)) / 0.24 * 0.72)

            # ACT 5: CERTLEGEND Official Owl Crest (cleanly framed above bottom CTA band — ZERO overlap!)
            else:
                dt = t - t5_start
                dur = total_dur - t5_start
                p = clamp(dt / max(0.1, dur))
                # Deep obsidian canvas matching logo_coruja background (#0b0e14)
                frame = Image.new("RGB", (W, H), (9, 12, 18))
                # Fit logo_coruja cleanly inside the upper 545px band with smooth majestic zoom-in
                scale = (0.74 + 0.04 * ease_out(p))
                lw = int(round(W * scale))
                lh = int(round(H * scale))
                logo_scaled = logo_raw.resize((lw, lh), Image.Resampling.BILINEAR)
                lx = (W - lw) // 2
                ly = 6
                frame.paste(logo_scaled, (lx, ly))
                frame = add_embers(frame, t, 0.90)

                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov, "RGBA")
                # Smooth fade seam under logo edge into solid CTA footer
                for y in range(180):
                    a_g = int(240 * ((y / 179.0) ** 1.15))
                    d.line((0, H - 180 + y, W, H - 180 + y), fill=(8, 10, 16, a_g))

                cta_a = ease_out((dt - 0.45) / 0.60)
                if cta_a > 0.01:
                    # Gold hairline separator cleanly below the CERTLEGEND wordmark
                    hw = int(260 * ease_out((dt - 0.35) / 0.65))
                    d.line((W // 2 - hw, 542, W // 2 + hw, 542), fill=(245, 199, 98, int(205 * cta_a)), width=2)
                    draw_centered_text(
                        d, "FORJE O SEU TÍTULO DE MESTRE",
                        556, fonts["finale_sub"],
                        (253, 230, 138, int(255 * cta_a)),
                    )
                    draw_pill(
                        d, "★  CERTLEGEND.COM.BR  ·  JOGUE GRÁTIS AGORA  ★",
                        W // 2, 622, fonts["url"],
                        (44, 28, 10, int(245 * cta_a)),
                        (253, 224, 71, int(255 * cta_a)),
                        (255, 251, 235, int(255 * cta_a)),
                        px=28, py=9,
                    )
                    draw_centered_text(
                        d, "AWS · Microsoft Azure · Google Cloud · Anthropic Claude  |  Uma produção de Fabio Lasalvia",
                        676, fonts["mini"],
                        (200, 184, 154, int(235 * cta_a)),
                    )
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt < 0.42:
                    flash = (1.0 - dt / 0.42) * 0.72
                if dt > dur - 0.85:
                    fade = clamp((dur - dt) / 0.85)
                    frame = ImageEnhance.Brightness(frame).enhance(fade)

            if flash > 0.01:
                frame = apply_flash(frame, flash)

            enc.stdin.write(frame.tobytes())

        enc.stdin.close()
        ret = enc.wait()
        if ret != 0:
            raise RuntimeError(f"ffmpeg encode failed with code {ret}")

    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    final_dur = probe_duration(OUT_MP4)
    print(f"✅ Wrote {OUT_MP4} ({final_dur:.2f}s, {size_mb:.2f} MB)")

    # Generate 3x3 QA storyboard sheet for visual verification
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(OUT_MP4),
            "-vf", f"fps=9/{final_dur:.2f},scale=426:240,tile=3x3",
            "-frames:v", "1", str(QA_GRID),
        ],
        check=True,
    )
    print(f"🖼️ Saved QA storyboard grid: {QA_GRID}")

    acts = [
        {"id": "t0", "tag": "ESTÚDIO", "headline": "UMA PRODUÇÃO DE FABIO LASALVIA", "startSec": 0.0, "endSec": round(t1_start, 2)},
        {"id": "t1", "tag": "PORTAL DO CONHECIMENTO", "headline": "ESTUDE JOGANDO · DOMINE A NUVEM E A IA", "startSec": round(t1_start, 2), "endSec": round(t2_start, 2)},
        {"id": "t2", "tag": "BATALHA REAL", "headline": "MODO PROVA REAL · TUTOR IA MESTRE ORION", "startSec": round(t2_start, 2), "endSec": round(t3_start, 2)},
        {"id": "t3", "tag": "17 TRILHAS OFICIAIS", "headline": "AWS · AZURE · GOOGLE CLOUD · ANTHROPIC CLAUDE", "startSec": round(t3_start, 2), "endSec": round(t4_start, 2)},
        {"id": "t4", "tag": "A FORJA DO MESTRE", "headline": "EVOLUA SEU AVATAR · CONQUISTE SEU BRASÃO", "startSec": round(t4_start, 2), "endSec": round(t5_start, 2)},
        {"id": "t5", "tag": "CERTLEGEND", "headline": "FORJE O SEU TÍTULO DE MESTRE · CERTLEGEND.COM.BR", "startSec": round(t5_start, 2), "endSec": round(final_dur, 2)},
    ]
    meta_out = WORK_DIR / "trailer_timeline_meta.json"
    meta_out.write_text(json.dumps({"totalDurationSec": round(final_dur, 2), "acts": acts}, indent=2, ensure_ascii=False))
    print(f"📝 Saved timeline metadata: {meta_out}")


if __name__ == "__main__":
    main()
