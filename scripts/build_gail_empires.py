#!/usr/bin/env python3
"""Build self-contained artifacts/gail_empires_aoe_preview.html from the base64-free template.

Injects:
  - EXAM_PACK_JSON: Versioned single-source exam content pack from content/gail-pack.json
      (88 official GAIL questions, 4 official exam sections, 7 territories,
       14 hashed Mestre Orion briefings, 10 HD Boss roster)
  - ART_ASSETS_B64: 25 optimized WebP visual assets from public/assets/empires/
  - BGM_AUDIO_B64: 4 instrumental loops from public/audio/bgm/ (campanha, cerco, simulado, vitoria)
  - MASTER_AUDIO_B64: 14 Mestre Orion briefing lessons + 7 hints + 5 campaign cues

Keeping content packs and binary assets outside artifacts/gail_empires_template.html
makes question/exam updates zero-friction and prevents context bloat.
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEMPLATE = ROOT / "artifacts" / "gail_empires_template.html"
DEFAULT_OUTPUT = ROOT / "artifacts" / "gail_empires_aoe_preview.html"
DEFAULT_PACK = ROOT / "content" / "gail-pack.json"
DEFAULT_CATALOG = ROOT / "content" / "certifications_catalog.json"
DEFAULT_FIREBASE_CONFIG = ROOT / "content" / "firebase-config.json"

ART_DIR = ROOT / "public" / "assets" / "empires"

BGM_FILES = {
    "campanha": ROOT / "public" / "audio" / "bgm" / "bgm_campanha.mp3",
    "cerco": ROOT / "public" / "audio" / "bgm" / "bgm_cerco.mp3",
    "simulado": ROOT / "public" / "audio" / "bgm" / "bgm_simulado.mp3",
    "vitoria": ROOT / "public" / "audio" / "bgm" / "bgm_vitoria.mp3",
}

SCHEDAR_DIR = ROOT / "public" / "audio" / "schedar"
ORION_DIR = ROOT / "public" / "audio" / "orion"


def encode_file(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Missing asset file: {path}")
    return base64.b64encode(path.read_bytes()).decode("ascii")


def build(
    template_path: Path,
    pack_path: Path,
    catalog_path: Path,
    firebase_config_path: Path,
    output_paths: list[Path],
    embed_reels: dict[str, Path] | None = None,
) -> None:
    if not template_path.is_file():
        raise FileNotFoundError(f"Missing template file: {template_path}")
    if not pack_path.is_file():
        raise FileNotFoundError(f"Missing exam pack file: {pack_path}")
    if not catalog_path.is_file():
        raise FileNotFoundError(f"Missing certifications catalog file: {catalog_path}")

    template = template_path.read_text(encoding="utf-8")

    for placeholder in (
        "__EXAM_PACK_JSON__",
        "__EXAM_PACKS_JSON__",
        "__CERT_CATALOG_JSON__",
        "__FIREBASE_CONFIG_JSON__",
        "__CF_WORKER_CODE_JSON__",
        "__INTRO_TIMELINE_JSON__",
        "__INTRO_VIDEOS_B64_JSON__",
        "__ART_ASSETS_B64__",
        "__ART_ASSET_URLS_JSON__",
        "__BGM_AUDIO_B64__",
        "__BGM_AUDIO_URLS_JSON__",
        "__MASTER_AUDIO_B64__",
        "__MASTER_AUDIO_URLS_JSON__",
    ):
        if placeholder not in template:
            raise ValueError(f"Expected placeholder {placeholder} not found in {template_path}")

    pack_data = json.loads(pack_path.read_text(encoding="utf-8"))
    q_count = len(pack_data.get("questions", []))
    if q_count < 10:
        raise RuntimeError(f"Exam pack {pack_path} has unexpectedly few questions ({q_count})")
    # Escape </script> defensively when embedding JSON inside a <script> tag
    pack_json = json.dumps(pack_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    catalog_data = json.loads(catalog_path.read_text(encoding="utf-8"))
    cert_count = len(catalog_data.get("certifications", []))
    catalog_json = json.dumps(catalog_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    # Load ALL active exam packs listed in certifications_catalog.json into EXAM_PACKS
    packs_map: dict[str, dict] = {"gail": pack_data}
    total_all_qs = q_count
    for cert in catalog_data.get("certifications", []):
        cid = cert.get("id")
        if not cid or cid == "gail":
            continue
        if cert.get("status") != "active":
            continue
        pf = cert.get("packFile")
        if not pf:
            continue
        cpath = ROOT / pf
        if not cpath.is_file():
            raise FileNotFoundError(f"Active certification '{cid}' missing pack file: {cpath}")
        cdata = json.loads(cpath.read_text(encoding="utf-8"))
        if len(cdata.get("questions", [])) < 10:
            raise RuntimeError(f"Active pack '{cid}' has unexpectedly few questions")
        packs_map[cid] = cdata
        total_all_qs += len(cdata.get("questions", []))
    packs_json = json.dumps(packs_map, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    if firebase_config_path.is_file():
        fb_data = json.loads(firebase_config_path.read_text(encoding="utf-8"))
    else:
        fb_data = {}
    fb_json = json.dumps(fb_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    cf_worker_path = ROOT / "cloudflare-worker" / "avatar-ai-worker.js"
    cf_worker_src = cf_worker_path.read_text(encoding="utf-8") if cf_worker_path.is_file() else ""
    cf_worker_json = json.dumps(cf_worker_src, ensure_ascii=False).replace("</", "<\\/")

    timeline_path = ROOT / "content" / "intro_timeline.json"
    if timeline_path.is_file():
        timeline_data = json.loads(timeline_path.read_text(encoding="utf-8"))
    else:
        timeline_data = {"totalDurationSec": 24.0, "videoPath": "/video/intro_longa.mp4", "acts": [], "reels": {}}
    timeline_json = json.dumps(timeline_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    intro_videos_map: dict[str, str] = {}
    intro_videos_kb = 0.0
    for reel_id, vid_path in (embed_reels or {}).items():
        if vid_path is None:
            continue
        if not vid_path.is_file():
            raise FileNotFoundError(f"Missing embedded video file for '{reel_id}': {vid_path}")
        intro_videos_kb += vid_path.stat().st_size / 1024.0
        intro_videos_map[reel_id] = encode_file(vid_path)
    intro_videos_json = json.dumps(intro_videos_map, ensure_ascii=True, separators=(",", ":"))

    art_files = sorted(p for p in ART_DIR.glob("*.webp") if not p.stem.startswith("intro_scene"))
    if len(art_files) < 25:
        raise RuntimeError(f"Expected >= 25 WebP art files in {ART_DIR}, found {len(art_files)}")
    # Keep only tiny above-the-fold UI crests/avatars inline for 0ms first paint;
    # serve all heavy maps, arenas, castles & bosses via Firebase CDN + SW cache (<1s 4G load!).
    INLINE_CORE_ART = {
        "crest_coruja_mestre",
        "logo_jogo_certificacao",
        "mestre_orion",
        "avatar_arquiteta",
        "avatar_mago",
        "avatar_guardia",
        "avatar_engenheiro",
        "avatar_estrategista",
    }
    dst_art_dir = ROOT / "artifacts" / "assets" / "empires"
    dst_art_dir.mkdir(parents=True, exist_ok=True)
    art_map: dict[str, str] = {}
    art_urls_map: dict[str, str] = {}
    art_raw_bytes = 0
    static_art_bytes = 0
    for path in art_files:
        dst_art = dst_art_dir / path.name
        if not dst_art.exists() or dst_art.stat().st_size != path.stat().st_size:
            dst_art.write_bytes(path.read_bytes())
        art_urls_map[path.stem] = f"/assets/empires/{path.name}"
        if path.stem in INLINE_CORE_ART:
            art_raw_bytes += path.stat().st_size
            art_map[path.stem] = encode_file(path)
        else:
            static_art_bytes += path.stat().st_size

    # Sync BGM MP3s into artifacts/audio/bgm/ for on-demand CDN + SW caching (saves 4.4 MB inline!)
    bgm_map: dict[str, str] = {}
    bgm_urls_map: dict[str, str] = {}
    bgm_raw_bytes = 0
    dst_bgm_dir = ROOT / "artifacts" / "audio" / "bgm"
    dst_bgm_dir.mkdir(parents=True, exist_ok=True)
    for key, path in BGM_FILES.items():
        if not path.is_file():
            raise FileNotFoundError(f"Missing BGM file: {path}")
        dst_bgm = dst_bgm_dir / path.name
        if not dst_bgm.exists() or dst_bgm.stat().st_size != path.stat().st_size:
            dst_bgm.write_bytes(path.read_bytes())
        bgm_raw_bytes += path.stat().st_size
        bgm_urls_map[key] = f"/audio/bgm/{path.name}"

    master_map: dict[str, str] = {}
    master_raw_bytes = 0

    schedar_files = sorted(SCHEDAR_DIR.glob("*.mp3"))
    orion_files = sorted(p for p in ORION_DIR.glob("*.mp3") if p.stem != "intro_trailer")
    if len(schedar_files) != 14:
        raise RuntimeError(f"Expected 14 schedar MP3 files in {SCHEDAR_DIR}, found {len(schedar_files)}")
    if len(orion_files) < 12:
        raise RuntimeError(f"Expected >= 12 orion MP3 files in {ORION_DIR}, found {len(orion_files)}")

    # Sync ALL Mestre Orion MP3s (including GAIL schedar + orion + all 11 tracks + FX) into artifacts/audio/<dir>/
    # so Firebase CDN + Service Worker cache them on demand without bloating initial HTML (saves 4.8 MB inline!)
    master_urls_map: dict[str, str] = {}
    ext_audio_bytes = 0
    for track_dir_name in ("schedar", "orion", "ccao", "ccar_f", "ccar_p", "ccdv_f", "ccdv_p", "cdl", "ace", "pca", "pmle", "pde", "pcse", "orion_fx"):
        src_dir = ROOT / "public" / "audio" / track_dir_name
        if not src_dir.is_dir():
            continue
        dst_dir = ROOT / "artifacts" / "audio" / track_dir_name
        dst_dir.mkdir(parents=True, exist_ok=True)
        for mp3_path in sorted(src_dir.glob("*.mp3")):
            if mp3_path.stem == "intro_trailer":
                continue
            if mp3_path.stat().st_size < 1000:
                continue
            dst_file = dst_dir / mp3_path.name
            if not dst_file.exists() or dst_file.stat().st_size != mp3_path.stat().st_size:
                dst_file.write_bytes(mp3_path.read_bytes())
            ext_audio_bytes += mp3_path.stat().st_size
            master_urls_map[mp3_path.stem] = f"/audio/{track_dir_name}/{mp3_path.name}"

    art_json = json.dumps(art_map, ensure_ascii=True, separators=(",", ":"))
    art_urls_json = json.dumps(art_urls_map, ensure_ascii=True, separators=(",", ":"))
    bgm_json = json.dumps(bgm_map, ensure_ascii=True, separators=(",", ":"))
    bgm_urls_json = json.dumps(bgm_urls_map, ensure_ascii=True, separators=(",", ":"))
    master_json = json.dumps(master_map, ensure_ascii=True, separators=(",", ":"))
    master_urls_json = json.dumps(master_urls_map, ensure_ascii=True, separators=(",", ":"))

    html = (
        template.replace("__EXAM_PACK_JSON__", pack_json, 1)
        .replace("__EXAM_PACKS_JSON__", packs_json, 1)
        .replace("__CERT_CATALOG_JSON__", catalog_json, 1)
        .replace("__FIREBASE_CONFIG_JSON__", fb_json, 1)
        .replace("__CF_WORKER_CODE_JSON__", cf_worker_json, 1)
        .replace("__INTRO_TIMELINE_JSON__", timeline_json, 1)
        .replace("__INTRO_VIDEOS_B64_JSON__", intro_videos_json, 1)
        .replace("__ART_ASSETS_B64__", art_json, 1)
        .replace("__ART_ASSET_URLS_JSON__", art_urls_json, 1)
        .replace("__BGM_AUDIO_B64__", bgm_json, 1)
        .replace("__BGM_AUDIO_URLS_JSON__", bgm_urls_json, 1)
        .replace("__MASTER_AUDIO_B64__", master_json, 1)
        .replace("__MASTER_AUDIO_URLS_JSON__", master_urls_json, 1)
    )

    leftover = re.findall(r"__[A-Z0-9_]*(?:B64|JSON)__", html)
    if leftover:
        raise RuntimeError(f"Unresolved template placeholders remain: {leftover}")

    print(
        f"Loaded {len(packs_map)} active exam packs ({', '.join(packs_map.keys())}, {total_all_qs} total questions) "
        f"+ {len(art_urls_map)} CDN WebPs ({static_art_bytes / 1024:.0f} KB external, {art_raw_bytes / 1024:.0f} KB inline core)."
    )

    for out_path in output_paths:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding="utf-8")
        print(f"Wrote {out_path} ({out_path.stat().st_size / (1024 * 1024):.2f} MB)")

    fb_label = fb_data.get("projectId") or "template (aguardando config)"
    vid_label = (
        f" + Embedded Cinema Reels ({', '.join(intro_videos_map.keys())}: {intro_videos_kb:.0f} KB raw)"
        if intro_videos_map
        else ""
    )
    reel_count = len(timeline_data.get("reels", {})) or 1
    print(
        f"Embedded Exam Pack {pack_data.get('certCode')} v{pack_data.get('examVersion')} "
        f"({q_count} questions) + Multi-Cert Catalog ({cert_count} tracks) + "
        f"Firebase ({fb_label}) + Cinema ({reel_count} reels){vid_label} + "
        f"{len(art_map)} inline core WebPs + {len(art_urls_map)} CDN WebPs + "
        f"{len(bgm_urls_map)} CDN BGM tracks ({bgm_raw_bytes / 1024:.0f} KB) + "
        f"{len(master_urls_map)} CDN cached MP3s ({ext_audio_bytes / 1024:.0f} KB)."
    )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build standalone Jogo da Certificacao HTML with exam pack, catalog, Firebase, cinema reels, art & audio.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE, help="Path to HTML template.")
    parser.add_argument("--pack", type=Path, default=DEFAULT_PACK, help="Path to versioned exam pack JSON.")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help="Path to multi-vendor certifications catalog JSON.")
    parser.add_argument("--firebase-config", type=Path, default=DEFAULT_FIREBASE_CONFIG, help="Path to public Firebase Web config JSON.")
    parser.add_argument("--embed-video", type=Path, default=None, help="Legacy alias for --embed-long.")
    parser.add_argument("--embed-long", type=Path, default=None, help="Optional compact MP4 for Long Opening (24s).")
    parser.add_argument("--embed-short", type=Path, default=None, help="Optional compact MP4 for Short Opening (6s).")
    parser.add_argument("--embed-trailer", type=Path, default=None, help="Optional compact MP4 for Official Trailer (43s).")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT, help="Primary output HTML path.")
    parser.add_argument(
        "--extra-out",
        type=Path,
        action="append",
        default=[],
        help="Additional output HTML path(s) (e.g. conversation artifact copy).",
    )
    args = parser.parse_args(argv)

    embed_reels: dict[str, Path] = {}
    long_path = args.embed_long or args.embed_video
    if long_path:
        embed_reels["long"] = long_path
    if args.embed_short:
        embed_reels["short"] = args.embed_short
    if args.embed_trailer:
        embed_reels["trailer"] = args.embed_trailer

    outputs = [args.out, *args.extra_out]
    build(args.template, args.pack, args.catalog, args.firebase_config, outputs, embed_reels)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
