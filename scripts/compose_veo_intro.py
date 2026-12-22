#!/usr/bin/env python3
"""
Jogo da Certificação — Compositor Cinematográfico Final (Veo 3D + Narração ElevenLabs + Apresentador + Motion Graphics)

Combina o vídeo 3D gerado (`media_inputs/gemini_generated_video_0fe96de3.mp4`, 40.0s, 1280x720, 24fps):
  - 0:00 – 0:10.5 (Cena 1 · Transformação): Narração ElevenLabs PT-BR + títulos Motion Graphics
  - 0:10.5 – 0:19.5 (Cena 2 · Batalha & Cidadela): Narração ElevenLabs PT-BR + títulos Motion Graphics
  - 0:19.5 – 0:29.9 (Cena 3 · Equipe & Certificações): Narração ElevenLabs PT-BR + títulos Motion Graphics
  - 0:30.0 – 0:40.0 (Cena 4 · Apresentador): Fala ORIGINAL intacta com sincronia labial perfeita + tarja elegante
  - 0:39.5 – 0:43.2 (Cena 5 · Encerramento Motion Graphics): Dissolve dourado para o brasão JOGO DA CERTIFICAÇÃO

Gera `artifacts/video/intro.mp4` otimizado para web (~6-8 MB, H.264 faststart, AAC 160k).
"""
from __future__ import annotations

import math
import os
import random
import subprocess
import tempfile
from pathlib import Path
from typing import List, Tuple

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SRC_VIDEO = ROOT / "media_inputs" / "gemini_generated_video_0fe96de3.mp4"
NARR_DIR = ROOT / "media_inputs" / "narration"
BGM_MP3 = ROOT / "public" / "audio" / "bgm" / "bgm_campanha.mp3"
OUT_MP4 = ROOT / "artifacts" / "video" / "intro.mp4"

W, H = 1280, 720
FPS = 24
ENDCARD_DUR = 3.8  # Crossfades 0.6s from 39.4s -> total ~43.2s

FONT_BOLD = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
FONT_SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_REG = [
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


def draw_centered_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    cx: float,
    y: float,
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int, int],
    shadow: Tuple[int, int, int, int] = (4, 6, 12, 235),
    off: int = 2,
) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    x = cx - tw / 2.0
    if shadow[3] > 0:
        draw.text((x + off, y + off), text, font=font, fill=shadow)
    draw.text((x, y), text, font=font, fill=fill)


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
    draw.rounded_rectangle(
        (cx - tw / 2 - pad_x, cy - th / 2 - pad_y, cx + tw / 2 + pad_x, cy + th / 2 + pad_y),
        radius=20,
        fill=bg,
        outline=border,
        width=2,
    )
    draw.text((cx - tw / 2, cy - th / 2 - 2), text, font=font, fill=fg)


def make_overlay_png(out_path: Path, tag: str, headline: str, sub: str = "", mode: str = "scene") -> None:
    """Renders crisp transparent 1280x720 RGBA Motion Graphics overlay PNG."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img, "RGBA")
    f_pill = load_font(FONT_BOLD, 17)
    f_head = load_font(FONT_BOLD, 30 if mode == "scene" else 34)
    f_sub = load_font(FONT_REG, 20)
    f_badge = load_font(FONT_BOLD, 16)

    # Subtle top & bottom framing hairlines
    draw.line((36, 20, W - 36, 20), fill=(245, 199, 98, 90), width=1)
    draw.line((36, H - 20, W - 36, H - 20), fill=(245, 199, 98, 90), width=1)

    if mode == "scene":
        # Top floating golden tag pill (cleanly above subjects)
        draw_pill(
            draw, tag, W / 2, 46, f_pill,
            bg=(15, 11, 8, 205), border=(245, 199, 98, 225), fg=(253, 230, 138, 255),
            pad_x=20, pad_y=7,
        )
        # Sleek dark gradient strip at bottom (never covers center action!)
        for dy in range(132):
            frac = dy / 131.0
            a = int(205 * (frac ** 1.55))
            draw.line((0, H - 132 + dy, W, H - 132 + dy), fill=(6, 9, 16, a))
        # Glowing gold accent line above title
        draw.line((W / 2 - 180, H - 104, W / 2 + 180, H - 104), fill=(245, 199, 98, 170), width=2)
        draw_centered_text(draw, headline, W / 2, H - 92, f_head, (254, 243, 199, 255))
        if sub:
            draw_centered_text(draw, sub, W / 2, H - 52, f_sub, (226, 212, 185, 242))
    elif mode == "presenter_lower":
        # Subtle lower-left studio nameplate while presenter speaks (zero face/hand obstruction!)
        x0, y0, x1, y1 = 40, H - 114, 468, H - 42
        draw.rounded_rectangle((x0, y0, x1, y1), radius=12, fill=(10, 14, 24, 212), outline=(245, 199, 98, 225), width=2)
        draw.rectangle((x0 + 12, y0 + 12, x0 + 17, y1 - 12), fill=(251, 191, 36, 255))
        draw.text((x0 + 28, y0 + 12), tag, font=f_badge, fill=(253, 230, 138, 255))
        draw.text((x0 + 28, y0 + 38), headline, font=load_font(FONT_REG, 17), fill=(226, 232, 240, 245))
    elif mode == "presenter_brand":
        # Bottom celebratory banner when presenter says "Bem-vindo ao Jogo da Certificação!"
        for dy in range(122):
            frac = dy / 121.0
            a = int(215 * (frac ** 1.5))
            draw.line((0, H - 122 + dy, W, H - 122 + dy), fill=(8, 11, 18, a))
        draw.line((W / 2 - 220, H - 100, W / 2 + 220, H - 100), fill=(251, 191, 36, 215), width=2)
        draw_centered_text(draw, headline, W / 2, H - 90, load_font(FONT_SERIF, 36), (251, 191, 36, 255))
        draw_centered_text(draw, sub, W / 2, H - 46, load_font(FONT_BOLD, 17), (254, 243, 199, 245))

    img.save(out_path)


def make_radial_glow(radius: int, color: Tuple[int, int, int], alpha_max: int) -> Image.Image:
    size = radius * 2
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    steps = 24
    for i in range(steps, 0, -1):
        r = int(radius * (i / steps))
        frac = 1.0 - (i / steps)
        a = int(alpha_max * (frac ** 1.85))
        draw.ellipse((radius - r, radius - r, radius + r, radius + r), fill=(*color, a))
    return img


def render_finale_endcard(out_mp4: Path, dur: float = ENDCARD_DUR) -> None:
    """Renders 3.8s 24fps radiant golden JOGO DA CERTIFICAÇÃO Motion Graphics end-card."""
    base = Image.new("RGBA", (W, H), (7, 11, 20, 255))
    base.alpha_composite(make_radial_glow(420, (24, 92, 168), 85), (W // 4 - 420, H // 2 - 420))
    base.alpha_composite(make_radial_glow(360, (217, 154, 38), 115), (W // 2 - 360, H // 2 - 380))
    base.alpha_composite(make_radial_glow(340, (214, 96, 48), 55), (3 * W // 4 - 340, H // 2 - 340))

    f_pill = load_font(FONT_BOLD, 18)
    f_serif62 = load_font(FONT_SERIF, 62)
    f_hero = load_font(FONT_SERIF, 72)
    f_med = load_font(FONT_BOLD, 24)
    f_small = load_font(FONT_BOLD, 19)

    rng = random.Random(777)
    embers = [
        (rng.uniform(0, W), rng.uniform(0, H), rng.uniform(22, 65), rng.uniform(1.8, 4.4), rng.uniform(0, 6.28), rng.choice([(253, 224, 71), (125, 211, 252), (253, 186, 116)]))
        for _ in range(68)
    ]

    total_frames = int(round(dur * FPS))
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        str(out_mp4),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for fi in range(total_frames):
            dt = fi / FPS
            frame = base.copy()
            draw = ImageDraw.Draw(frame, "RGBA")

            for ex, ey, spd, rad, ph, col in embers:
                x = (ex + math.sin(dt * 1.4 + ph) * 26.0) % W
                y = (ey - spd * dt) % H
                a = int(175 * (0.55 + 0.45 * math.sin(dt * 4.0 + ph)))
                draw.ellipse((x - rad, y - rad, x + rad, y + rad), fill=(*col, a))

            draw.line((36, 20, W - 36, 20), fill=(245, 199, 98, 100), width=1)
            draw.line((36, H - 20, W - 36, H - 20), fill=(245, 199, 98, 100), width=1)

            # Rotating golden portal rings
            cx, cy = W / 2, H / 2 - 10
            for k in range(6):
                a0 = (dt * 34 + k * 60) % 360
                draw.arc((cx - 245, cy - 245, cx + 245, cy + 245), start=a0, end=a0 + 36, fill=(251, 191, 36, 185), width=4)
            for k in range(10):
                a0 = (-dt * 52 + k * 36) % 360
                draw.arc((cx - 196, cy - 196, cx + 196, cy + 196), start=a0, end=a0 + 20, fill=(254, 243, 199, 145), width=3)

            act_a = ease_out_cubic(dt / 0.55)
            ys = int((1.0 - ease_out_back(clamp(dt / 0.75))) * 30)
            draw_pill(draw, "✦ PORTAL DAS CERTIFICAÇÕES ✦", W / 2, 182 + ys, f_pill, (28, 19, 10, int(235 * act_a)), (245, 199, 98, int(245 * act_a)), (253, 230, 138, int(255 * act_a)))
            draw_centered_text(draw, "JOGO DA", W / 2, 228 + ys, f_serif62, (254, 243, 199, int(255 * act_a)))
            draw_centered_text(draw, "CERTIFICAÇÃO", W / 2, 302 + ys, f_hero, (251, 191, 36, int(255 * act_a)))

            lh = int(285 * ease_out_cubic(clamp((dt - 0.25) / 0.6)))
            if lh > 4:
                draw.line((W / 2 - lh, 404, W / 2 + lh, 404), fill=(251, 191, 36, int(245 * act_a)), width=3)
            sub_a = ease_out_cubic(clamp((dt - 0.4) / 0.55))
            draw_centered_text(draw, "DE PROFISSIONAL A MESTRE CERTIFICADO", W / 2, 424, f_med, (253, 230, 138, int(255 * sub_a)))
            cta_a = ease_out_cubic(clamp((dt - 0.75) / 0.55))
            draw_pill(draw, "✦ ESCOLHA SUA CLASSE · COMECE AGORA ✦", W / 2, 506, f_small, (122, 82, 22, int(240 * cta_a)), (254, 243, 199, int(245 * cta_a)), (255, 251, 235, int(255 * cta_a)), pad_x=26, pad_y=12)

            if dt > dur - 0.45:
                fa = int(255 * clamp((dt - (dur - 0.45)) / 0.45))
                draw.rectangle((0, 0, W, H), fill=(5, 8, 14, fa))

            proc.stdin.write(frame.convert("RGB").tobytes())
    finally:
        proc.stdin.close()
        err = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
        if proc.wait() != 0:
            raise RuntimeError(f"Endcard render failed:\n{err[-1000:]}")


def main() -> None:
    assert SRC_VIDEO.exists(), f"Missing {SRC_VIDEO}"
    for s in ("seg1.mp3", "seg2.mp3", "seg3.mp3"):
        assert (NARR_DIR / s).exists(), f"Missing {NARR_DIR / s}"

    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        ov1 = tmp / "ov1.png"
        ov2 = tmp / "ov2.png"
        ov3 = tmp / "ov3.png"
        ov4 = tmp / "ov4.png"
        ov5 = tmp / "ov5.png"
        endcard_mp4 = tmp / "endcard.mp4"

        make_overlay_png(
            ov1,
            "✦ PORTAL DA TRANSFORMAÇÃO ✦",
            "ESTUDE JOGANDO · TORNE-SE UM MESTRE",
            "Cada conceito dominado transforma conhecimento em poder real",
            mode="scene",
        )
        make_overlay_png(
            ov2,
            "◆ BATALHA PELO CONHECIMENTO ◆",
            "CHEFES REAIS DE PROVA · EVOLUA SUA CIDADELA",
            "Cenários de exame, revisão inteligente e simulados oficiais",
            mode="scene",
        )
        make_overlay_png(
            ov3,
            "✦ EQUIPE AO VIVO & TRILHAS DE CERTIFICAÇÕES ✦",
            "DESAFIE SEUS COLEGAS · CONQUISTE NOVOS REINOS",
            "Campanha 100% na nuvem com classificação e salas multijogador",
            mode="scene",
        )
        make_overlay_png(
            ov4,
            "✦ MESTRE DO PORTAL",
            "Jogo da Certificação · 100% na Nuvem",
            mode="presenter_lower",
        )
        make_overlay_png(
            ov5,
            "",
            "JOGO DA CERTIFICAÇÃO",
            "DE PROFISSIONAL A MESTRE CERTIFICADO",
            mode="presenter_brand",
        )

        print("1/2 Renderizando encerramento animado JOGO DA CERTIFICAÇÃO (3.8s)...")
        render_finale_endcard(endcard_mp4, ENDCARD_DUR)

        print("2/2 Compondo vídeo 3D + Motion Graphics + Narração ElevenLabs + Apresentador original...")
        # Video timeline:
        #   0.0 - 40.0s: Veo 3D footage with crisp faded PNG Motion Graphics overlays
        #   39.4s xfade (0.6s) -> 43.2s: Radiant golden JOGO DA CERTIFICAÇÃO End-Card
        # Audio timeline:
        #   - Narration seg1 (atempo=1.06 -> ~9.95s) placed at 0.4s (finishes ~10.35s)
        #   - Narration seg2 (atempo=1.02 -> ~6.22s) placed at 11.4s (finishes ~17.62s)
        #   - Narration seg3 (atempo=1.00 -> ~3.94s) placed at 21.2s (finishes ~25.14s)
        #   - Veo original audio:
        #       0.0 - 29.6s: sidechain-ducked smoothly under narration (keeps all magical whooshes & dragon blasts!)
        #       29.6 - 40.0s: 100% PURE untouched Presenter lip-synced speech & orchestral climax!
        #       39.8 - 43.2s: gentle warm orchestral outro pad from bgm_campanha fading smoothly to silence!
        filter_complex = (
            # Prepare overlays with clean alpha fade-in / fade-out
            "[2:v]format=rgba,fade=t=in:st=0.6:d=0.45:alpha=1,fade=t=out:st=9.5:d=0.5:alpha=1[o1];"
            "[3:v]format=rgba,fade=t=in:st=11.0:d=0.45:alpha=1,fade=t=out:st=18.6:d=0.5:alpha=1[o2];"
            "[4:v]format=rgba,fade=t=in:st=20.2:d=0.45:alpha=1,fade=t=out:st=28.8:d=0.5:alpha=1[o3];"
            "[5:v]format=rgba,fade=t=in:st=30.4:d=0.4:alpha=1,fade=t=out:st=35.4:d=0.4:alpha=1[o4];"
            "[6:v]format=rgba,fade=t=in:st=36.0:d=0.45:alpha=1,fade=t=out:st=39.3:d=0.4:alpha=1[o5];"
            # Base Veo video + subtle fade-in + overlays
            "[0:v]scale=1280:720,fps=24,setsar=1,fade=t=in:st=0:d=0.35[v0];"
            "[v0][o1]overlay=0:0:enable='between(t,0.5,10.1)'[v1];"
            "[v1][o2]overlay=0:0:enable='between(t,10.9,19.2)'[v2];"
            "[v2][o3]overlay=0:0:enable='between(t,20.1,29.4)'[v3];"
            "[v3][o4]overlay=0:0:enable='between(t,30.3,35.9)'[v4];"
            "[v4][o5]overlay=0:0:enable='between(t,35.9,39.8)'[vmain];"
            # Crossfade seamlessly into radiant End-Card at 39.4s
            "[1:v]scale=1280:720,fps=24,setsar=1[vend];"
            "[vmain][vend]xfade=transition=fade:duration=0.6:offset=39.4,format=yuv420p[vout];"
            # Prepare 3 ElevenLabs narration tracks with warm cinema vocal EQ + delays
            "[7:a]aresample=48000,aformat=channel_layouts=stereo,atempo=1.06,"
            "highpass=f=75,equalizer=f=150:t=q:w=1.2:g=2.2,equalizer=f=3000:t=q:w=1.4:g=1.8,"
            "volume=1.35,adelay=400|400[n1];"
            "[8:a]aresample=48000,aformat=channel_layouts=stereo,atempo=1.02,"
            "highpass=f=75,equalizer=f=150:t=q:w=1.2:g=2.2,equalizer=f=3000:t=q:w=1.4:g=1.8,"
            "volume=1.35,adelay=11400|11400[n2];"
            "[9:a]aresample=48000,aformat=channel_layouts=stereo,"
            "highpass=f=75,equalizer=f=150:t=q:w=1.2:g=2.2,equalizer=f=3000:t=q:w=1.4:g=1.8,"
            "volume=1.35,adelay=21200|21200[n3];"
            "[n1][n2][n3]amix=inputs=3:duration=longest:normalize=0,apad=whole_dur=43.2,asplit=2[nsc_raw][nmix];"
            "[nsc_raw]atrim=0:29.5,asetpts=PTS-STARTPTS[nsc];"
            # Split Veo audio: 0-29.5s ducked softly during narration, 29.5-40.0s 100% pure untouched Presenter speech!
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:29.5,asetpts=PTS-STARTPTS,volume=0.82[va_early];"
            "[va_early][nsc]sidechaincompress=threshold=0.03:ratio=5.5:attack=35:release=380[va_early_duck];"
            "[0:a]aresample=48000,aformat=channel_layouts=stereo,atrim=29.5:40.0,asetpts=PTS-STARTPTS,volume=1.08,afade=t=out:st=9.8:d=0.7[va_pres];"
            "[va_early_duck][va_pres]concat=n=2:v=0:a=1,apad=whole_dur=43.2[va_full];"
            # Subtle orchestral end-card resolve tail (39.3s -> 43.2s)
            "[10:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:4.0,asetpts=PTS-STARTPTS,"
            "volume=0.38,afade=t=in:st=0:d=0.6,afade=t=out:st=2.6:d=1.3,adelay=39200|39200,apad=whole_dur=43.2[tail];"
            # Final cinema mix + gentle peak limiter
            "[va_full][nmix][tail]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[aout]"
        )

        OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
        cmd = [
            "ffmpeg", "-y",
            "-i", str(SRC_VIDEO),
            "-i", str(endcard_mp4),
            "-loop", "1", "-t", "10.5", "-i", str(ov1),
            "-loop", "1", "-t", "19.5", "-i", str(ov2),
            "-loop", "1", "-t", "29.6", "-i", str(ov3),
            "-loop", "1", "-t", "36.2", "-i", str(ov4),
            "-loop", "1", "-t", "40.0", "-i", str(ov5),
            "-i", str(NARR_DIR / "seg1.mp3"),
            "-i", str(NARR_DIR / "seg2.mp3"),
            "-i", str(NARR_DIR / "seg3.mp3"),
            "-i", str(BGM_MP3),
            "-filter_complex", filter_complex,
            "-map", "[vout]",
            "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "160k",
            "-t", "43.2",
            str(OUT_MP4),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"FFmpeg composite failed:\n{res.stderr[-1800:]}")

    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    print(f"OK! Vídeo cinematográfico final salvo em {OUT_MP4} ({size_mb:.2f} MB, 43.2s)")


if __name__ == "__main__":
    main()
