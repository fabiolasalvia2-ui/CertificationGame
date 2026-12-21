#!/usr/bin/env python3
"""Build self-contained artifacts/gail_empires_aoe_preview.html from the base64-free template.

Injects:
  - ART_ASSETS_B64: 25 optimized WebP visual assets from public/assets/empires/
      (7 isometric arenas, 4 evolving castles, 10 bosses, 2 ally units,
       Mestre Orion portrait, hand-painted archipelago map)
  - BGM_AUDIO_B64: 3 Age of Empires instrumental loops from public/audio/bgm/
      (campanha, cerco, vitoria)
  - MASTER_AUDIO_B64: 14 Mestre Orion briefing lessons from public/audio/schedar/
      + 7 spoiler-free territory hints & 5 campaign cues from public/audio/orion/

Keeping binary assets outside artifacts/gail_empires_template.html avoids huge single-line
diffs and prevents LLM context bloat when editing the game UI/logic.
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

ART_DIR = ROOT / "public" / "assets" / "empires"

BGM_FILES = {
    "campanha": ROOT / "public" / "audio" / "bgm" / "bgm_campanha.mp3",
    "cerco": ROOT / "public" / "audio" / "bgm" / "bgm_cerco.mp3",
    "vitoria": ROOT / "public" / "audio" / "bgm" / "bgm_vitoria.mp3",
}

SCHEDAR_DIR = ROOT / "public" / "audio" / "schedar"
ORION_DIR = ROOT / "public" / "audio" / "orion"


def encode_file(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Missing asset file: {path}")
    return base64.b64encode(path.read_bytes()).decode("ascii")


def build(template_path: Path, output_paths: list[Path]) -> None:
    if not template_path.is_file():
        raise FileNotFoundError(f"Missing template file: {template_path}")

    template = template_path.read_text(encoding="utf-8")

    for placeholder in ("__ART_ASSETS_B64__", "__BGM_AUDIO_B64__", "__MASTER_AUDIO_B64__"):
        if placeholder not in template:
            raise ValueError(f"Expected placeholder {placeholder} not found in {template_path}")

    art_files = sorted(ART_DIR.glob("*.webp"))
    if len(art_files) < 25:
        raise RuntimeError(f"Expected 25 WebP art files in {ART_DIR}, found {len(art_files)}")
    art_map: dict[str, str] = {}
    art_raw_bytes = 0
    for path in art_files:
        art_raw_bytes += path.stat().st_size
        art_map[path.stem] = encode_file(path)

    bgm_map: dict[str, str] = {}
    bgm_raw_bytes = 0
    for key, path in BGM_FILES.items():
        bgm_raw_bytes += path.stat().st_size
        bgm_map[key] = encode_file(path)

    master_map: dict[str, str] = {}
    master_raw_bytes = 0

    schedar_files = sorted(SCHEDAR_DIR.glob("*.mp3"))
    orion_files = sorted(ORION_DIR.glob("*.mp3"))
    if len(schedar_files) != 14:
        raise RuntimeError(f"Expected 14 schedar MP3 files in {SCHEDAR_DIR}, found {len(schedar_files)}")
    if len(orion_files) != 12:
        raise RuntimeError(f"Expected 12 orion MP3 files in {ORION_DIR}, found {len(orion_files)}")

    for path in (*schedar_files, *orion_files):
        key = path.stem
        if key in master_map:
            raise RuntimeError(f"Duplicate audio key: {key}")
        master_raw_bytes += path.stat().st_size
        master_map[key] = encode_file(path)

    art_json = json.dumps(art_map, ensure_ascii=True, separators=(",", ":"))
    bgm_json = json.dumps(bgm_map, ensure_ascii=True, separators=(",", ":"))
    master_json = json.dumps(master_map, ensure_ascii=True, separators=(",", ":"))

    html = (
        template.replace("__ART_ASSETS_B64__", art_json, 1)
        .replace("__BGM_AUDIO_B64__", bgm_json, 1)
        .replace("__MASTER_AUDIO_B64__", master_json, 1)
    )

    leftover = re.findall(r"__[A-Z0-9_]*B64__", html)
    if leftover:
        raise RuntimeError(f"Unresolved asset placeholders remain: {leftover}")

    for out_path in output_paths:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding="utf-8")
        print(f"Wrote {out_path} ({out_path.stat().st_size / (1024 * 1024):.2f} MB)")

    print(
        f"Embedded {len(art_map)} HD WebP artworks ({art_raw_bytes / 1024:.0f} KB raw) + "
        f"{len(bgm_map)} BGM tracks ({bgm_raw_bytes / 1024:.0f} KB raw) + "
        f"{len(schedar_files)} briefing lessons + {len(orion_files)} Orion cues "
        f"({master_raw_bytes / 1024:.0f} KB raw)."
    )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build standalone GAIL Empires HTML with embedded art & audio.")
    parser.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE, help="Path to HTML template.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUTPUT, help="Primary output HTML path.")
    parser.add_argument(
        "--extra-out",
        type=Path,
        action="append",
        default=[],
        help="Additional output HTML path(s) (e.g. conversation artifact copy).",
    )
    args = parser.parse_args(argv)

    outputs = [args.out, *args.extra_out]
    build(args.template, outputs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
