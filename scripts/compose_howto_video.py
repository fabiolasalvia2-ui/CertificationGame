#!/usr/bin/env python3
"""
CertLegend — Vídeo Tutorial "Como Jogar com o Mestre Orion" (HD 1280x720, 30fps, H.264 + AAC 192k)

Formato "Mentor no Canto + Tela Real Interativa":
  - Tela principal mostra capturas HD reais do CertLegend (artifacts/gail_empires_aoe_preview.html)
    com caixas douradas pulsantes e etiquetas apontando exatamente para os botões explicados
  - Canto inferior direito mostra o Mestre Orion em moldura Picture-in-Picture com halo luminoso
    e equalizador de 9 barras reagindo em tempo real ao volume real da narração (RMS frame-a-frame!)
  - Barra superior mostra o progresso dos 7 passos + barra de legenda limpa no canto inferior esquerdo
  - Trilha instrumental suave (bgm_campanha.mp3) com sidechain-ducking sob a voz oficial do Mestre Orion
"""
from __future__ import annotations

import array
import json
import math
import os
import subprocess
import tempfile
import urllib.request
import wave
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
HOWTO_DIR = ROOT / "media_inputs" / "howto_v1"
SCREENS_DIR = HOWTO_DIR / "screens"
META_PATH = HOWTO_DIR / "screens_meta.json"
EMPIRES_DIR = ROOT / "public" / "assets" / "empires"
FORGE_DIR = ROOT / "media_inputs" / "forge"
BGM_PATH = ROOT / "public" / "audio" / "bgm" / "bgm_campanha.mp3"
OUT_MP4 = ROOT / "artifacts" / "video" / "como_jogar.mp4"
QA_GRID = Path("/tmp/qa_como_jogar.jpg")

W, H = 1280, 720
FPS = 30

VOICE_ID = "DteIEjMXUS22aWAXO1zG"  # Marcelo - Mestre Orion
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
FONT_REG = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
]

# 7 clear walkthrough chapters matching the 7 captured HD screens
CHAPTERS = [
    {
        "id": "ch01_portal",
        "screen": "01_portal",
        "title": "PORTAL E CONTA NA NUVEM",
        "caption_title": "1. Entre e salve sua jornada na nuvem",
        "caption_body": "Use sua Conta Google ou e-mail, crie seu Avatar Evolutivo e registre certificações que já possui.",
        "vo": (
            "Olá, comandante! Eu sou o Mestre Orion. No CertLegend, seu estudo vira uma campanha salva na nuvem. "
            "Entre com sua Conta Google ou e-mail para guardar seu progresso, forjar seu avatar evolutivo e registrar certificações que você já conquistou."
        ),
        "callouts": [
            ("google_btn", "▸ ENTRE COM GOOGLE OU E-MAIL", (56, 189, 248), 0.05, 0.55),
            ("avatar_btn", "▸ FORJE SEU AVATAR EVOLUTIVO", (251, 191, 36), 0.45, 0.92),
            ("trails_nav", "▸ 17 TRILHAS OFICIAIS", (52, 211, 153), 0.60, 0.98),
        ],
    },
    {
        "id": "ch02_trails",
        "screen": "02_trails",
        "title": "SALÃO DOS 17 REINOS",
        "caption_title": "2. Escolha entre 4 Grandes Provedores",
        "caption_body": "Filtre por AWS, Microsoft Azure, Google Cloud ou Anthropic Claude e lance sua campanha.",
        "vo": (
            "No Salão dos Reinos, escolha entre dezessete certificações oficiais da A W S, Microsoft Azure, Google Cloud e Anthropic Claude. "
            "Filtre pelo provedor desejado e clique em Iniciar Campanha ou Modo Prova Real."
        ),
        "callouts": [
            ("filter_aws", "▸ FILTRE POR AWS, AZURE, GCP OU CLAUDE", (245, 158, 11), 0.05, 0.58),
            ("start_btn", "▸ INICIAR CAMPANHA POR ILHAS", (251, 191, 36), 0.50, 0.95),
            ("real_exam_btn", "▸ OU MODO PROVA REAL", (56, 189, 248), 0.65, 0.98),
        ],
    },
    {
        "id": "ch03_briefing",
        "screen": "03_briefing",
        "title": "AULAS DO MESTRE ORION",
        "caption_title": "3. Estude antes de batalhar (em Português!)",
        "caption_body": "Aulas diretas ao ponto, regras de ouro e áudio em sequência no Modo Podcast.",
        "vo": (
            "Antes de cada batalha, eu apresento aulas objetivas em português, sem spoilers das questões. "
            "Leia os mapas mentais, ouça minha explicação ou revise tudo no Modo Podcast com a tela bloqueada."
        ),
        "callouts": [
            ("play_audio", "▸ OUÇA AS AULAS EM ÁUDIO PT-BR", (52, 211, 153), 0.12, 0.85),
        ],
    },
    {
        "id": "ch04_battle",
        "screen": "04_battle",
        "title": "ARENA, TRADUÇÃO EN/PT E TUTOR IA",
        "caption_title": "4. Derrote chefes com tradução 1-clique e Tutor IA",
        "caption_body": "Alternar Inglês/Português na hora e clique em qualquer alternativa para tirar dúvidas com o Mestre Orion IA.",
        "vo": (
            "Na arena, cada acerto derrota chefes e evolui sua cidadela. Nas provas internacionais, clique em Traduzir para alternar entre inglês e português. "
            "Ficou em dúvida? Toque em qualquer alternativa e meu Tutor de Inteligência Artificial explica a pegadinha na hora."
        ),
        "callouts": [
            ("translate_btn", "▸ TRADUZIR INGLÊS / PORTUGUÊS [T]", (251, 191, 36), 0.15, 0.58),
            ("debrief_box", "▸ EXPLICAÇÃO + TUTOR IA POR ALTERNATIVA", (52, 211, 153), 0.50, 0.98),
        ],
    },
    {
        "id": "ch05_exam_real",
        "screen": "05_exam_real",
        "title": "MODO PROVA REAL",
        "caption_title": "5. Simulado fiel ao centro de provas oficial",
        "caption_body": "Cronômetro regressivo, marcar para revisão, mapa de questões navegável e nota no final.",
        "vo": (
            "Quando quiser treinar em ritmo oficial, ative o Modo Prova Real: cronômetro regressivo, botão para marcar questões para revisão, "
            "mapa navegável de todas as perguntas e resultado completo entregue só ao finalizar a prova."
        ),
        "callouts": [
            ("timer_pill", "▸ CRONÔMETRO OFICIAL", (251, 191, 36), 0.08, 0.55),
            ("flag_btn", "▸ MARCAR PARA REVISÃO", (56, 189, 248), 0.35, 0.78),
            ("grid_btn", "▸ MAPA DE QUESTÕES + ENTREGAR", (52, 211, 153), 0.60, 0.98),
        ],
    },
    {
        "id": "ch06_radar",
        "screen": "06_radar",
        "title": "RADAR 0-1000 E PLANO DE ESTUDOS",
        "caption_title": "6. Plano automático até a data da sua prova",
        "caption_body": "Nota estimada ponderada por domínio, meta diária por minutos e Caderno de Erros SRS.",
        "vo": (
            "No Radar de Prontidão, veja sua nota estimada de zero a mil e informe a data do seu exame. "
            "Eu monto seu plano diário automático e guardo cada erro no Caderno Inteligente para revisar na hora certa."
        ),
        "callouts": [
            ("gauge", "▸ NOTA ESTIMADA (0 A 1000)", (56, 189, 248), 0.06, 0.52),
            ("study_plan", "▸ PLANO POR DATA DA PROVA", (251, 191, 36), 0.42, 0.88),
            ("srs_btn", "▸ DEFENDER MEMÓRIA (SRS)", (244, 114, 182), 0.65, 0.98),
        ],
    },
    {
        "id": "ch07_card",
        "screen": "07_master_card",
        "title": "DUELOS, RAIDS E CARTÃO LINKEDIN",
        "caption_title": "7. Compartilhe conquistas e desafie sua equipe",
        "caption_body": "Envie Links de Duelo, jogue Raids Co-op em equipe e baixe seu Cartão HD pronto para o LinkedIn!",
        "vo": (
            "Por fim, desafie amigos com um Link de Duelo, participe de Raids em equipe e baixe seu Cartão de Mestre pronto para postar no LinkedIn. "
            "Escolha sua primeira trilha agora e forje o seu título de mestre!"
        ),
        "callouts": [
            ("canvas", "▸ CARTÃO DE MESTRE 1200x630 HD", (251, 191, 36), 0.10, 0.68),
            ("dl_btn", "▸ BAIXAR PNG + COPIAR POST LINKEDIN", (52, 211, 153), 0.45, 0.96),
        ],
    },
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


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def synthesize_orion_chapters() -> Dict[str, Tuple[Path, float]]:
    HOWTO_DIR.mkdir(parents=True, exist_ok=True)
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    out: Dict[str, Tuple[Path, float]] = {}

    for ch in CHAPTERS:
        cid = ch["id"]
        text = ch["vo"]
        raw_mp3 = HOWTO_DIR / f"{cid}_raw.mp3"
        master_wav = HOWTO_DIR / f"{cid}_master.wav"

        if not raw_mp3.exists() or raw_mp3.stat().st_size < 4000:
            if not api_key:
                raise RuntimeError("ELEVENLABS_API_KEY missing in environment")
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128"
            payload = json.dumps({
                "text": text,
                "model_id": MODEL_ID,
                "language_code": "pt",
                "voice_settings": {
                    "stability": 0.48,
                    "similarity_boost": 0.84,
                    "style": 0.32,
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
            print(f"  🎙️ Synthesized {cid} ({len(text)} chars)")

        # Ritmo GAIL mentor voice master (clear, warm, brisk 1.22x walkthrough cadence)
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(raw_mp3),
                "-af",
                "atempo=1.22,"
                "highpass=f=75,"
                "equalizer=f=150:width_type=o:width=1.2:g=2.0,"
                "equalizer=f=320:width_type=o:width=1.0:g=-1.8,"
                "equalizer=f=3400:width_type=o:width=1.1:g=2.2,"
                "acompressor=threshold=-17dB:ratio=2.8:attack=10:release=120:makeup=2.2,"
                "loudnorm=I=-15.5:TP=-1.5:LRA=6.5",
                "-ar", "48000", "-ac", "1", str(master_wav),
            ],
            check=True,
        )
        dur = probe_duration(master_wav)
        out[cid] = (master_wav, dur)
        print(f"  ✅ Mastered {cid}: {dur:.2f}s")

    return out


def compute_rms_envelope(wav_path: Path, total_frames: int, fps: int = FPS) -> List[float]:
    """Computes normalized per-frame speech loudness [0..1] for Mestre Orion's live audio-reactive halo & equalizer."""
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        n_ch = wf.getnchannels()
        raw = wf.readframes(wf.getnframes())
    samples = array.array("h")
    samples.frombytes(raw)
    if n_ch > 1:
        samples = samples[::n_ch]
    spf = max(1, int(sr / fps))
    env = []
    for fi in range(total_frames):
        s0 = fi * spf
        s1 = min(len(samples), s0 + spf)
        if s0 >= len(samples):
            env.append(0.0)
            continue
        acc = 0.0
        cnt = s1 - s0
        # Subsample every 4th sample for speed
        step = 4
        n_used = 0
        for i in range(s0, s1, step):
            v = samples[i] / 32768.0
            acc += v * v
            n_used += 1
        rms = math.sqrt(acc / max(1, n_used))
        env.append(clamp(rms * 4.8, 0.0, 1.0))
    # Smooth slightly for natural studio meter motion
    smoothed = []
    prev = 0.0
    for val in env:
        prev = prev * 0.45 + val * 0.55
        smoothed.append(prev)
    return smoothed


def make_circular_portrait(img_path: Path, diameter: int) -> Image.Image:
    im = Image.open(img_path).convert("RGBA")
    iw, ih = im.size
    side = min(iw, ih)
    # Center crop focusing nicely on Mestre Orion's face & shoulders
    x0 = (iw - side) // 2
    y0 = max(0, int((ih - side) * 0.18))
    cropped = im.crop((x0, y0, x0 + side, y0 + side)).resize((diameter, diameter), Image.Resampling.LANCZOS)
    mask = Image.new("L", (diameter, diameter), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse((2, 2, diameter - 3, diameter - 3), fill=255)
    out = Image.new("RGBA", (diameter, diameter), (0, 0, 0, 0))
    out.paste(cropped, (0, 0), mask)
    return out


def draw_pill(
    d: ImageDraw.ImageDraw,
    text: str,
    x: int,
    y: int,
    font: ImageFont.FreeTypeFont,
    bg: Tuple[int, int, int, int],
    border: Tuple[int, int, int, int],
    fg: Tuple[int, int, int, int],
    px: int = 12,
    py: int = 5,
    centered: bool = False,
):
    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    if centered:
        x0 = int(x - tw / 2 - px)
        y0 = int(y - th / 2 - py)
    else:
        x0, y0 = x, y
    x1 = x0 + tw + px * 2
    y1 = y0 + th + py * 2
    # Keep cleanly inside viewport
    if x1 > W - 16:
        dx = x1 - (W - 16)
        x0 -= dx
        x1 -= dx
    if x0 < 16:
        dx = 16 - x0
        x0 += dx
        x1 += dx
    d.rounded_rectangle((x0, y0, x1, y1), radius=999, fill=bg, outline=border, width=2)
    d.text((x0 + px, y0 + py - bbox[1] * 0.55), text, font=font, fill=fg)


def draw_callout_box(
    ov: Image.Image,
    rect: List[int],
    label: str,
    accent: Tuple[int, int, int],
    alpha: float,
    t: float,
    font: ImageFont.FreeTypeFont,
    scale_info: Tuple[float, float, float],
):
    """Draws an animated glowing highlight box + floating pointer badge mapped to the zoomed screen transform."""
    if alpha <= 0.02:
        return
    sx, sy, z = scale_info
    # Map original 1280x720 DOM coords through the stage transform
    x0 = int((rect[0] - sx) * z) - 5
    y0 = int((rect[1] - sy) * z) - 5
    x1 = int((rect[2] - sx) * z) + 5
    y1 = int((rect[3] - sy) * z) + 5

    # Clamp inside safe stage zone (below top header 52px, above caption bar 615px)
    x0 = max(10, min(W - 40, x0))
    y0 = max(56, min(590, y0))
    x1 = max(x0 + 28, min(W - 10, x1))
    y1 = max(y0 + 22, min(615, y1))

    pulse = 0.65 + 0.35 * math.sin(t * 7.5)
    a = clamp(alpha)
    d = ImageDraw.Draw(ov, "RGBA")

    # Outer soft glow border
    for pad, w_a in [(6, 55), (3, 125)]:
        d.rounded_rectangle(
            (x0 - pad, y0 - pad, x1 + pad, y1 + pad),
            radius=12,
            outline=(*accent, int(w_a * pulse * a)),
            width=3,
        )
    # Crisp main highlight frame + light translucent tint
    d.rounded_rectangle(
        (x0, y0, x1, y1),
        radius=10,
        fill=(*accent, int(24 * pulse * a)),
        outline=(*accent, int(250 * a)),
        width=3,
    )

    # Corner targeting brackets
    cl = min(14, (x1 - x0) // 4, (y1 - y0) // 4)
    br_col = (255, 250, 220, int(255 * a))
    d.line((x0, y0 + cl, x0, y0, x0 + cl, y0), fill=br_col, width=3)
    d.line((x1 - cl, y0, x1, y0, x1, y0 + cl), fill=br_col, width=3)
    d.line((x0, y1 - cl, x0, y1, x0 + cl, y1), fill=br_col, width=3)
    d.line((x1 - cl, y1, x1, y1, x1, y1 - cl), fill=br_col, width=3)

    # Floating pointer pill above or below box (avoiding Mestre Orion PiP bottom-right!)
    pill_y = y0 - 34 if y0 > 96 else y1 + 8
    if pill_y > 575:
        pill_y = max(58, y0 - 34)
    pill_x = x0
    if pill_x > 760 and pill_y > 410:
        pill_x = max(24, x0 - 220)
    draw_pill(
        d, label, pill_x, pill_y, font,
        (14, 11, 8, int(240 * a)),
        (*accent, int(250 * a)),
        (255, 248, 224, int(255 * a)),
        px=12, py=5, centered=False,
    )


def draw_orion_pip(
    frame: Image.Image,
    orion_circ: Image.Image,
    rms: float,
    t: float,
    fonts: Dict[str, ImageFont.FreeTypeFont],
    alpha: float = 1.0,
) -> Image.Image:
    """Draws the signature Mestre Orion Picture-in-Picture studio card in the bottom-right corner."""
    if alpha <= 0.02:
        return frame
    a = clamp(alpha)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov, "RGBA")

    # Card coordinates (bottom-right corner, sleek compact studio frame)
    cx0, cy0, cx1, cy1 = 1022, 466, 1262, 704
    cx = (cx0 + cx1) // 2

    # Soft shadow behind PiP card
    d.rounded_rectangle((cx0 - 4, cy0 - 2, cx1 + 4, cy1 + 6), radius=20, fill=(0, 0, 0, int(155 * a)))
    # Dark imperial glass card
    d.rounded_rectangle(
        (cx0, cy0, cx1, cy1),
        radius=18,
        fill=(14, 11, 8, int(238 * a)),
        outline=(245, 199, 98, int((195 + 60 * rms) * a)),
        width=3,
    )
    # Inner decorative hairline
    d.rounded_rectangle(
        (cx0 + 5, cy0 + 5, cx1 - 5, cy1 - 5),
        radius=14,
        outline=(185, 138, 53, int(125 * a)),
        width=1,
    )

    # Speaking aura rings around Mestre Orion's portrait (reacting directly to real voice amplitude!)
    px_center = cx
    py_center = cy0 + 84
    base_r = 68
    aura_r = int(base_r + 6 + rms * 14)
    d.ellipse(
        (px_center - aura_r, py_center - aura_r, px_center + aura_r, py_center + aura_r),
        fill=(251, 191, 36, int((28 + 62 * rms) * a)),
        outline=(253, 224, 71, int((110 + 140 * rms) * a)),
        width=2,
    )

    # Paste Mestre Orion portrait with subtle alive breathing motion while speaking
    breath = 1.0 + rms * 0.032 + math.sin(t * 3.0) * 0.008
    d_sz = int(round(132 * breath))
    por = orion_circ.resize((d_sz, d_sz), Image.Resampling.BILINEAR)
    px0 = px_center - d_sz // 2
    py0 = py_center - d_sz // 2
    ov.paste(por, (px0, py0), por)

    # Crisp gold rim around circular portrait
    r_rim = d_sz // 2
    d.ellipse(
        (px_center - r_rim, py_center - r_rim, px_center + r_rim, py_center + r_rim),
        outline=(253, 224, 71, int(250 * a)),
        width=3,
    )

    # Live 9-bar audio-reactive waveform equalizer right under portrait
    n_bars = 9
    bar_w = 8
    gap = 6
    total_w = n_bars * bar_w + (n_bars - 1) * gap
    bx_start = cx - total_w // 2
    by_base = cy0 + 184
    for bi in range(n_bars):
        center_bias = 1.0 - abs(bi - (n_bars - 1) / 2.0) / 4.8
        wave_mod = 0.55 + 0.45 * math.sin(t * 14.0 + bi * 1.15)
        bh = int(4 + (22 * rms * center_bias * wave_mod))
        bx = bx_start + bi * (bar_w + gap)
        col = (52, 211, 153, int(245 * a)) if rms > 0.14 else (180, 150, 95, int(170 * a))
        d.rounded_rectangle((bx, by_base - bh, bx + bar_w, by_base), radius=3, fill=col)

    # Mentor name & subtitle
    name_txt = "MESTRE ORION"
    nb = d.textbbox((0, 0), name_txt, font=fonts["pip_name"])
    d.text((cx - (nb[2] - nb[0]) // 2, cy0 + 190), name_txt, font=fonts["pip_name"], fill=(253, 230, 138, int(255 * a)))
    sub_txt = "GUIA OFICIAL · CERTLEGEND"
    sb = d.textbbox((0, 0), sub_txt, font=fonts["pip_sub"])
    d.text((cx - (sb[2] - sb[0]) // 2, cy0 + 213), sub_txt, font=fonts["pip_sub"], fill=(156, 216, 186, int(235 * a)))

    return Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")


def main() -> None:
    print("🎓 Building CertLegend 'Como Jogar com Mestre Orion' HD Tutorial Video (1280x720 · 30fps)...")
    if not META_PATH.exists():
        raise FileNotFoundError(f"Missing screenshot metadata: {META_PATH}. Run capture_howto_screens.py first.")
    screens_meta = json.loads(META_PATH.read_text(encoding="utf-8"))

    vo_map = synthesize_orion_chapters()

    # Build exact chapter timeline from real ElevenLabs durations + clean 0.65s breathing pauses + 3.6s outro
    timeline = []
    cur_t = 0.45
    for idx, ch in enumerate(CHAPTERS):
        wav_p, dur = vo_map[ch["id"]]
        start = cur_t
        end = start + dur + 0.65
        timeline.append({
            "idx": idx,
            "ch": ch,
            "wav": wav_p,
            "vo_start": start + 0.18,
            "vo_dur": dur,
            "start": start,
            "end": end,
        })
        cur_t = end
    outro_start = cur_t
    total_dur = outro_start + 3.80
    total_frames = int(round(total_dur * FPS))
    print(f"⏱️ Total 'Como Jogar' duration: {total_dur:.2f}s ({total_frames} frames, 7 chapters + outro)")

    with tempfile.TemporaryDirectory(prefix="cl_howto_") as td:
        tmp = Path(td)
        # 1. Combine all 7 Mestre Orion voiceover WAVs onto exact timeline
        vo_combined = tmp / "orion_vo_all.wav"
        cmd_vo = ["ffmpeg", "-y", "-v", "error"]
        f_vo = []
        v_labels = []
        for idx, item in enumerate(timeline):
            cmd_vo += ["-i", str(item["wav"])]
            ms = int(round(item["vo_start"] * 1000))
            f_vo.append(f"[{idx}:a]adelay={ms}|{ms},apad=whole_dur={total_dur:.3f}[v{idx}]")
            v_labels.append(f"[v{idx}]")
        f_vo.append(
            f"{''.join(v_labels)}amix=inputs={len(timeline)}:duration=longest:normalize=0,"
            f"atrim=0:{total_dur:.3f}[vout]"
        )
        cmd_vo += ["-filter_complex", ";".join(f_vo), "-map", "[vout]", "-ar", "48000", "-ac", "1", str(vo_combined)]
        subprocess.run(cmd_vo, check=True)

        # Compute per-frame RMS envelope directly from the combined Orion voice track!
        rms_env = compute_rms_envelope(vo_combined, total_frames, FPS)

        # 2. Mix warm looped bgm_campanha.mp3 softly sidechain-ducked under Mestre Orion's voice
        audio_master = tmp / "howto_audio_master.wav"
        fc_mix = ";".join([
            "[0:a]pan=stereo|c0=c0|c1=c0,asplit=2[vo_main][vo_sc]",
            f"[1:a]aloop=loop=-1:size=2800000,atrim=0:{total_dur:.3f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d=1.2,afade=t=out:st={total_dur - 1.5:.3f}:d=1.5,volume=0.28[bgm_raw]",
            "[bgm_raw][vo_sc]sidechaincompress=threshold=0.02:ratio=3.5:attack=25:release=380:makeup=1.0[bgm_duck]",
            "[bgm_duck][vo_main]amix=inputs=2:duration=longest:normalize=0,"
            f"atrim=0:{total_dur:.3f},loudnorm=I=-15.0:TP=-1.2:LRA=7[aout]",
        ])
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-i", str(vo_combined),
                "-i", str(BGM_PATH),
                "-filter_complex", fc_mix,
                "-map", "[aout]", "-ar", "48000", "-ac", "2", str(audio_master),
            ],
            check=True,
        )
        print(f"  🎵 Mastered Mestre Orion + gentle BGM audio ({probe_duration(audio_master):.2f}s)")

        # Load all 7 crisp screenshots + Mestre Orion circular portrait + CertLegend crest
        screens: Dict[str, Image.Image] = {}
        for ch in CHAPTERS:
            sk = ch["screen"]
            sp = SCREENS_DIR / f"{sk}.png"
            screens[sk] = Image.open(sp).convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
        orion_circ = make_circular_portrait(EMPIRES_DIR / "mestre_orion.webp", 160)
        logo_raw = Image.open(FORGE_DIR / "logo_coruja.jpg").convert("RGB")

        fonts = {
            "hdr_brand": load_font(FONT_SERIF, 17),
            "hdr_step": load_font(FONT_BOLD, 14),
            "cap_title": load_font(FONT_BOLD, 20),
            "cap_body": load_font(FONT_REG, 15),
            "callout": load_font(FONT_BOLD, 14),
            "pip_name": load_font(FONT_SERIF, 18),
            "pip_sub": load_font(FONT_BOLD, 11),
            "outro_sub": load_font(FONT_BOLD, 22),
            "outro_url": load_font(FONT_BOLD, 25),
            "outro_mini": load_font(FONT_BOLD, 13),
        }

        # Stream HD frames to H.264 encoder
        OUT_MP4.parent.mkdir(parents=True, exist_ok=True)
        enc = subprocess.Popen(
            [
                "ffmpeg", "-y", "-v", "error",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                "-i", str(audio_master),
                "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                "-shortest", str(OUT_MP4),
            ],
            stdin=subprocess.PIPE,
        )

        for fi in range(total_frames):
            t = fi / FPS
            rms = rms_env[fi] if fi < len(rms_env) else 0.0

            # OUTRO CARD (final 3.8s)
            if t >= outro_start:
                dt = t - outro_start
                dur = total_dur - outro_start
                p = clamp(dt / max(0.1, dur))
                frame = Image.new("RGB", (W, H), (9, 12, 18))
                scale = 0.74 + 0.03 * ease_out(p)
                lw, lh = int(round(W * scale)), int(round(H * scale))
                frame.paste(logo_raw.resize((lw, lh), Image.Resampling.BILINEAR), ((W - lw) // 2, 6))
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov, "RGBA")
                for y in range(180):
                    d.line((0, H - 180 + y, W, H - 180 + y), fill=(8, 10, 16, int(242 * (y / 179.0))))
                a_cta = ease_out(dt / 0.55)
                hw = int(250 * a_cta)
                d.line((W // 2 - hw, 542, W // 2 + hw, 542), fill=(245, 199, 98, int(210 * a_cta)), width=2)
                t_sub = "PRONTO PARA SUA PRIMEIRA CONQUISTA?"
                sb = d.textbbox((0, 0), t_sub, font=fonts["outro_sub"])
                d.text((W // 2 - (sb[2] - sb[0]) // 2, 558), t_sub, font=fonts["outro_sub"], fill=(253, 230, 138, int(255 * a_cta)))
                draw_pill(
                    d, "★  CERTLEGEND.COM.BR  ·  FORJE O SEU TÍTULO DE MESTRE  ★",
                    W // 2, 622, fonts["outro_url"],
                    (44, 28, 10, int(245 * a_cta)), (253, 224, 71, int(255 * a_cta)),
                    (255, 251, 235, int(255 * a_cta)), px=26, py=9, centered=True,
                )
                t_foot = "17 Trilhas Oficiais (AWS · Azure · Google Cloud · Claude)  |  Uma produção de Fabio Lasalvia"
                fb_box = d.textbbox((0, 0), t_foot, font=fonts["outro_mini"])
                d.text((W // 2 - (fb_box[2] - fb_box[0]) // 2, 676), t_foot, font=fonts["outro_mini"], fill=(200, 184, 154, int(235 * a_cta)))
                frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")
                if dt > dur - 0.7:
                    frame = ImageEnhance.Brightness(frame).enhance(clamp((dur - dt) / 0.7))
                enc.stdin.write(frame.tobytes())
                continue

            # Find active chapter
            active = timeline[0]
            for item in timeline:
                if item["start"] <= t < item["end"]:
                    active = item
                    break
            ch = active["ch"]
            ch_idx = active["idx"]
            dt = max(0.0, t - active["start"])
            ch_dur = max(0.1, active["end"] - active["start"])
            p = clamp(dt / ch_dur)

            # Subtle cinematic slow zoom (1.00 -> 1.032) on the real HD CertLegend screen
            zoom = 1.0 + 0.032 * p
            vw = W / zoom
            vh = H / zoom
            sx = (W - vw) * 0.5
            sy = (H - vh) * 0.45
            src_im = screens[ch["screen"]]
            frame = src_im.crop((sx, sy, sx + vw, sy + vh)).resize((W, H), Image.Resampling.BILINEAR)

            # Crossfade smoothly from previous chapter on first 0.35s
            if ch_idx > 0 and dt < 0.35:
                prev_im = screens[timeline[ch_idx - 1]["ch"]["screen"]]
                frame = Image.blend(prev_im, frame, ease_out(dt / 0.35))
            elif ch_idx == 0 and t < 0.45:
                black = Image.new("RGB", (W, H), (8, 10, 16))
                frame = Image.blend(black, frame, ease_out(t / 0.45))

            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov, "RGBA")

            # 1. Animated Golden Callout Boxes over real DOM rects for this chapter!
            rects = screens_meta.get(ch["screen"], {})
            for r_key, r_label, r_accent, p0, p1 in ch["callouts"]:
                rect = rects.get(r_key)
                if not rect:
                    continue
                if p0 <= p <= p1:
                    c_in = ease_out((p - p0) / 0.08)
                    c_out = 1.0 - ease_out((p - (p1 - 0.08)) / 0.08) if p > (p1 - 0.08) else 1.0
                    draw_callout_box(ov, rect, r_label, r_accent, c_in * c_out, t, fonts["callout"], (sx, sy, zoom))

            # 2. Top Studio Chapter Header Bar (48px translucent imperial strip)
            d.rectangle((0, 0, W, 48), fill=(10, 12, 18, 226))
            d.line((0, 48, W, 48), fill=(217, 174, 86, 210), width=2)
            d.text((20, 13), "✦ COMO JOGAR O CERTLEGEND", font=fonts["hdr_brand"], fill=(253, 224, 128, 255))
            step_lbl = f"PASSO {ch_idx + 1}/7  ·  {ch['title']}"
            d.text((352, 15), step_lbl, font=fonts["hdr_step"], fill=(235, 225, 200, 245))

            # 7-step golden progress bar on top right
            seg_w, seg_h, seg_gap = 34, 8, 6
            bar_x0 = W - 20 - (7 * seg_w + 6 * seg_gap)
            for si in range(7):
                bx0 = bar_x0 + si * (seg_w + seg_gap)
                by0 = 20
                d.rounded_rectangle((bx0, by0, bx0 + seg_w, by0 + seg_h), radius=4, fill=(45, 36, 24, 215))
                if si < ch_idx:
                    d.rounded_rectangle((bx0, by0, bx0 + seg_w, by0 + seg_h), radius=4, fill=(52, 211, 153, 245))
                elif si == ch_idx:
                    fw = max(4, int(seg_w * p))
                    d.rounded_rectangle((bx0, by0, bx0 + fw, by0 + seg_h), radius=4, fill=(253, 224, 71, 255))

            # 3. Bottom-Left Clean Key-Takeaway Caption Card (never overlaps Mestre Orion on right!)
            cap_a = clamp(ease_out(dt / 0.35) * (1.0 - ease_out((dt - (ch_dur - 0.35)) / 0.35) if dt > ch_dur - 0.35 else 1.0))
            d.rounded_rectangle(
                (20, 622, 996, 704),
                radius=14,
                fill=(11, 13, 19, int(232 * cap_a)),
                outline=(217, 174, 86, int(215 * cap_a)),
                width=2,
            )
            # Gold left accent bar
            d.rounded_rectangle((28, 632, 34, 694), radius=3, fill=(253, 224, 71, int(250 * cap_a)))
            d.text((48, 631), ch["caption_title"], font=fonts["cap_title"], fill=(254, 240, 138, int(255 * cap_a)))
            d.text((48, 663), ch["caption_body"], font=fonts["cap_body"], fill=(235, 228, 210, int(248 * cap_a)))

            frame = Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB")

            # 4. Mestre Orion Picture-in-Picture Studio Overlay (bottom-right with live audio-reactive halo & equalizer!)
            pip_a = ease_out(t / 0.65)
            frame = draw_orion_pip(frame, orion_circ, rms, t, fonts, alpha=pip_a)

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
        {
            "id": f"h{item['idx'] + 1}",
            "tag": f"PASSO {item['idx'] + 1}/7",
            "headline": item["ch"]["title"],
            "startSec": round(item["start"], 2),
            "endSec": round(item["end"], 2),
        }
        for item in timeline
    ]
    acts.append({
        "id": "h8",
        "tag": "CERTLEGEND",
        "headline": "FORJE O SEU TÍTULO DE MESTRE · CERTLEGEND.COM.BR",
        "startSec": round(outro_start, 2),
        "endSec": round(final_dur, 2),
    })
    meta_out = HOWTO_DIR / "howto_timeline_meta.json"
    meta_out.write_text(json.dumps({"totalDurationSec": round(final_dur, 2), "acts": acts}, indent=2, ensure_ascii=False))
    print(f"📝 Saved timeline metadata: {meta_out}")


if __name__ == "__main__":
    main()
