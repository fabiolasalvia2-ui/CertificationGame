#!/usr/bin/env python3
"""
Generate 28 Mestre Orion studio MP3s (ElevenLabs Flash v2.5 + Ritmo GAIL 1.15x):
  - 24 dynamic combat, streak, Simulado, Co-op Raid, Daily Boss, SRS & Podcast cues
  - 4 official 2026 PCA Case Study audio briefings (EHR, Altostrat, Cymbal, KnightMotives)
Output: public/audio/orion_fx/<id>.mp3 + content/orion_fx_voice_manifest.json
"""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "audio" / "orion_fx"
MANIFEST_PATH = ROOT / "content" / "orion_fx_voice_manifest.json"

VOICE_ID = "DteIEjMXUS22aWAXO1zG"  # Marcelo - Mestre Orion
MODEL_ID = "eleven_flash_v2_5"

CLIPS: list[dict[str, str]] = [
    # --- Dynamic Combat & Streak Cues (24) ---
    {"id": "fx_streak_3", "kind": "fx", "title": "Combo 3x", "text": "Três acertos seguidos, Comandante! Sua estratégia está afiada."},
    {"id": "fx_streak_5", "kind": "fx", "title": "Combo 5x", "text": "Cinco vitórias consecutivas! A cidadela inimiga treme diante do seu domínio!"},
    {"id": "fx_streak_8", "kind": "fx", "title": "Combo 8x Lendário", "text": "Oito acertos sem errar! Você já pensa como um verdadeiro Mestre da Certificação!"},
    {"id": "fx_select_two", "kind": "fx", "title": "Atenção: Escolha Duas", "text": "Atenção, Comandante... esta onda exige duas ordens corretas. Leia com calma antes de atacar."},
    {"id": "fx_crit_hit", "kind": "fx", "title": "Ataque Imperial Crítico", "text": "Golpe Imperial certeiro! Dano dobrado direto no ponto fraco do guardião!"},
    {"id": "fx_overclock_armed", "kind": "fx", "title": "Ataque Imperial Armado", "text": "Ataque Imperial armado! Confiança máxima — acerto em dobro ou muralha exposta."},
    {"id": "fx_shield_block", "kind": "fx", "title": "Escudo Absorveu", "text": "O escudo da cidadela segurou o impacto! Aproveite para revisar a explicação e contra-atacar."},
    {"id": "fx_boss_slain", "kind": "fx", "title": "Guardião Derrotado", "text": "Guardião derrotado! Relíquia capturada e território dominado!"},
    {"id": "fx_sim_pass", "kind": "fx", "title": "Simulado Aprovado", "text": "Aprovado no Simulado Oficial, Comandante! Sua nota superou o corte — seu nome entra para a Ordem dos Mestres!"},
    {"id": "fx_sim_close", "kind": "fx", "title": "Simulado Quase Lá", "text": "Você chegou muito perto da aprovação! Use a Missão Cirúrgica nos dois domínios mais fracos e volte mais forte."},
    {"id": "fx_sim_retry", "kind": "fx", "title": "Simulado Revisão", "text": "Recuar faz parte da estratégia. Revise o Radar de Prontidão, ouça as aulas no Modo Podcast e tente novamente."},
    {"id": "fx_camp_win", "kind": "fx", "title": "Campanha Concluída", "text": "Vitória memorável na campanha! Cada onda dominada deixa sua aprovação real muito mais próxima."},
    {"id": "fx_nice_1", "kind": "fx", "title": "Acerto Firme 1", "text": "Decisão cirúrgica, Comandante! Exatamente o que a banca oficial espera."},
    {"id": "fx_nice_2", "kind": "fx", "title": "Acerto Firme 2", "text": "Excelente leitura de cenário! Você desviou da pegadinha com maestria."},
    {"id": "fx_miss_1", "kind": "fx", "title": "Erro Didático 1", "text": "Cuidado com essa armadilha clássica da prova. Leia a explicação em português — na próxima você crava!"},
    {"id": "fx_miss_2", "kind": "fx", "title": "Erro Didático 2", "text": "Esse erro vale ouro agora para não cair no exame oficial. Se quiser, peça para eu explicar de outro jeito!"},
    {"id": "fx_raid_start", "kind": "fx", "title": "Raid Cooperativa Iniciada", "text": "Atenção, Guilda! Raid Cooperativa iniciada — somem seus acertos e usem o Escudo do Aliado para derrubar o Mega-Chefe!"},
    {"id": "fx_ally_shield", "kind": "fx", "title": "Escudo do Aliado Ativado", "text": "Escudo do Aliado erguido! A muralha da Guilda está protegida contra o próximo contra-ataque do Mega-Chefe!"},
    {"id": "fx_raid_victory", "kind": "fx", "title": "Raid Cooperativa Vencida", "text": "O Mega-Chefe caiu diante da força da Guilda! Vitória épica em equipe, Comandantes!"},
    {"id": "fx_daily_start", "kind": "fx", "title": "Desafio Diário Iniciado", "text": "Desafio Diário Global liberado! Vença o guardião de hoje para manter sua ofensiva acesa."},
    {"id": "fx_daily_win", "kind": "fx", "title": "Desafio Diário Vencido", "text": "Desafio Diário conquistado! Sua ofensiva cresce — constância diária é o segredo da aprovação."},
    {"id": "fx_srs_alert", "kind": "fx", "title": "Defesa de Memória SRS", "text": "Alerta no arquipélago! Conceitos antigos estão sob cerco — vamos reforçar sua memória de longo prazo agora."},
    {"id": "fx_podcast_welcome", "kind": "fx", "title": "Modo Podcast Iniciado", "text": "Modo Podcast do Mestre Orion ativado. Coloque os fones e aproveite a revisão guiada em português."},
    {"id": "fx_podcast_complete", "kind": "fx", "title": "Playlist Concluída", "text": "Você concluiu toda a trilha em áudio! Sua mente está pronta para encarar as ondas na arena."},

    # --- 4 Official 2026 PCA Case Study Narrations ---
    {
        "id": "pca_case_ehr",
        "kind": "pca_case",
        "title": "Estudo de Caso PCA · EHR Healthcare",
        "text": (
            "Estudo de Caso oficial da prova P-C-A: E-H-R Healthcare. "
            "É uma provedora líder de prontuário eletrônico em saúde que migrou sistemas críticos de data centers antigos para a nuvem. "
            "Na prova, lembre dos três pilares deles: conformidade rígida com H-I-P-A-A, alta disponibilidade multi-região sem perda de dados clínicos "
            "e modernização de contêineres com G-K-E, monitoramento contínuo e acesso seguro via redes privadas e Cloud Interconnect."
        ),
    },
    {
        "id": "pca_case_altostrat",
        "kind": "pca_case",
        "title": "Estudo de Caso PCA · Altostrat Media",
        "text": (
            "Estudo de Caso oficial da prova P-C-A: Altostrat Media. "
            "Trata-se de uma grande produtora e distribuidora global de entretenimento e streaming de mídia. "
            "Ao responder questões sobre a Altostrat, foque em escala elástica para picos imprevisíveis de audiência, "
            "entrega de vídeo com baixa latência via Media C-D-N e Load Balancing global, pipelines de análise de audiência em tempo real com Pub Sub e BigQuery, e controle rigoroso de custos com armazenamento em camadas."
        ),
    },
    {
        "id": "pca_case_cymbal",
        "kind": "pca_case",
        "title": "Estudo de Caso PCA · Cymbal Retail",
        "text": (
            "Estudo de Caso oficial da prova P-C-A: Cymbal Retail. "
            "Uma gigante varejista multicanal com milhares de lojas físicas e comércio eletrônico de alto volume. "
            "Na prova, priorize estoque e pedidos consistentes globalmente com Cloud Spanner ou bancos gerenciados resilientes, "
            "conformidade P-C-I para pagamentos, microsserviços em G-K-E e Cloud Run com deploys graduais sem queda em datas como Black Friday, além de recomendações e analytics unificados no BigQuery."
        ),
    },
    {
        "id": "pca_case_knightmotives",
        "kind": "pca_case",
        "title": "Estudo de Caso PCA · KnightMotives Automotive",
        "text": (
            "Estudo de Caso oficial da prova P-C-A: KnightMotives Automotive. "
            "Montadora de veículos conectados e autônomos que ingere telemetria massiva de milhões de sensores em movimento. "
            "Nas questões da KnightMotives, pense imediatamente em ingestão escalável com Pub Sub e Dataflow, "
            "séries temporais de baixa latência no Bigtable, segurança de ponta a ponta contra invasões com V-P-C Service Controls e Binary Authorization, e pipelines de M-L para modelos embarcados seguros."
        ),
    },
]


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def gen_one(api_key: str, item: dict[str, str]) -> dict:
    out_mp3 = OUT_DIR / f"{item['id']}.mp3"
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}?output_format=mp3_44100_128"
    payload = json.dumps({
        "text": item["text"],
        "model_id": MODEL_ID,
        "language_code": "pt",
        "voice_settings": {
            "stability": 0.58,
            "similarity_boost": 0.80,
            "style": 0.0,
            "use_speaker_boost": True,
            "speed": 1.06,
        },
    }).encode("utf-8")

    raw_bytes = None
    char_cost = None
    for attempt in range(4):
        req = urllib.request.Request(
            url,
            data=payload,
            headers={"xi-api-key": api_key, "Content-Type": "application/json", "Accept": "audio/mpeg"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                raw_bytes = resp.read()
                char_cost = resp.headers.get("character-cost")
                break
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise RuntimeError(f"HTTP {e.code}: {body[:200]}") from e

    assert raw_bytes and len(raw_bytes) > 1500
    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tf.write(raw_bytes)
        raw_p = Path(tf.name)
    try:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            "ffmpeg", "-y", "-v", "error", "-i", str(raw_p),
            "-af", "atempo=1.15,highpass=f=65,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "1", "-ar", "44100", "-b:a", "64k", str(out_mp3),
        ], check=True)
    finally:
        raw_p.unlink(missing_ok=True)

    dur = round(float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=nw=1:nk=1", str(out_mp3),
    ], text=True).strip()), 2)
    return {
        "id": item["id"],
        "kind": item["kind"],
        "title": item["title"],
        "model": MODEL_ID,
        "file": str(out_mp3.relative_to(ROOT)),
        "chars": len(item["text"]),
        "charCost": int(char_cost) if (char_cost and str(char_cost).isdigit()) else None,
        "durationSec": dur,
        "sizeBytes": out_mp3.stat().st_size,
        "scriptHash": sha12(item["text"]),
        "updatedAt": dt.date.today().isoformat(),
    }


def main() -> int:
    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        print("Missing ELEVENLABS_API_KEY", file=sys.stderr)
        return 1
    manifest: dict[str, dict] = {}
    if MANIFEST_PATH.is_file():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    pending = []
    for item in CLIPS:
        mp3 = OUT_DIR / f"{item['id']}.mp3"
        prev = manifest.get(item["id"])
        if mp3.is_file() and mp3.stat().st_size > 1500 and prev and prev.get("scriptHash") == sha12(item["text"]):
            continue
        pending.append(item)

    tot_chars = sum(len(x["text"]) for x in CLIPS)
    print(f"Generating {len(pending)}/{len(CLIPS)} Orion FX & PCA Case MP3s ({tot_chars:,} chars, est ~{round(tot_chars*0.201):,} credits)...", flush=True)

    lock = threading.Lock()
    spent = [0]
    errs = []

    def work(item):
        try:
            rec = gen_one(api_key, item)
            with lock:
                manifest[item["id"]] = rec
                spent[0] += rec.get("charCost") or 0
                print(f"  OK {item['id']:24s} ({rec['durationSec']:5.2f}s, cost={rec['charCost']})", flush=True)
        except Exception as exc:
            with lock:
                errs.append(f"{item['id']}: {exc}")
                print(f"  ERR {item['id']}: {exc}", flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(work, pending))

    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total_cost = sum((v.get("charCost") or 0) for v in manifest.values())
    total_kb = sum(v.get("sizeBytes", 0) for v in manifest.values()) / 1024
    print(f"DONE: {len(manifest)}/28 clips | run_credits={spent[0]:,} | total_credits={total_cost:,} | size={total_kb:.1f} KB | errors={len(errs)}")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
