#!/usr/bin/env python3
"""
Generate Mestre Orion studio MP3 narrations for all 10 expansion certifications
(CDL, ACE, PCA, PMLE, PDE, PCSE, CCAR-F, CCAR-P, CCDV-F, CCDV-P) using the
approved ElevenLabs Flash v2.5 + Marcelo + Ritmo GAIL (1.15x) pipeline.

Features:
  - Strict validation mode (--validate-only) verifying 100% 1:1 ID parity with
    content/packs/<cert>-pack.json, zero forbidden chars, and exact credit estimate.
  - Idempotent & resumable via content/all_tracks_voice_manifest.json (scriptHash).
  - Controlled concurrency (--workers 3) with retry/backoff on HTTP 429/5xx.
  - Hard live credit safety cap (--max-credits, summing real `character-cost` headers).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT / "scripts" / "voice_scripts"
PACKS_DIR = ROOT / "content" / "packs"
AUDIO_BASE = ROOT / "public" / "audio"
MANIFEST_PATH = ROOT / "content" / "all_tracks_voice_manifest.json"

ALL_TRACKS = [
    "ccar_f", "ccar_p", "ccdv_f", "ccdv_p",
    "cdl", "ace", "pca", "pmle", "pde", "pcse",
]

VOICE_ID = "DteIEjMXUS22aWAXO1zG"  # Marcelo - Deep & Immersive Narrator (Mestre Orion)
MODEL_ID = "eleven_flash_v2_5"    # Approved by Fabio Lasalvia (~0.20 credits/char)


def sha12(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def load_and_validate(tracks: list[str]) -> tuple[list[tuple[str, dict]], list[str]]:
    errors: list[str] = []
    all_items: list[tuple[str, dict]] = []
    global_ids: dict[str, str] = {}

    total_chars = 0
    total_lessons = 0
    total_hints = 0

    print("=" * 88)
    print("MESTRE ORION — STUDIO SCRIPT VALIDATION & CREDIT BUDGET (ELEVENLABS FLASH V2.5)")
    print("=" * 88)
    print(f"{'TRACK':<8} {'LESSONS':>7} {'HINTS':>6} {'TOTAL':>6} {'CHARS':>8} {'AVG_L':>6} {'AVG_H':>6} {'EST_CRED (0.201x)':>18}")
    print("-" * 88)

    for cid in tracks:
        pack_path = PACKS_DIR / f"{cid}-pack.json"
        script_path = SCRIPTS_DIR / f"{cid}.json"
        if not script_path.is_file():
            errors.append(f"[{cid}] Missing voice script file: {script_path}")
            continue
        pack = json.loads(pack_path.read_text(encoding="utf-8"))
        items = json.loads(script_path.read_text(encoding="utf-8"))

        expected_lessons = set()
        expected_hints = set()
        for tid, b in pack["briefings"].items():
            if b.get("hintAudioId"):
                expected_hints.add(b["hintAudioId"])
            for les in b["lessons"]:
                expected_lessons.add(les["audioId"])
        expected_all = expected_lessons | expected_hints

        found_ids = set()
        l_lens, h_lens = [], []
        track_chars = 0
        for item in items:
            iid = item.get("id", "")
            kind = item.get("kind", "")
            text = (item.get("text") or "").strip()
            if iid in found_ids:
                errors.append(f"[{cid}] Duplicate id in script file: {iid}")
            found_ids.add(iid)
            if iid in global_ids:
                errors.append(f"[{cid}] Global duplicate id {iid} (also in {global_ids[iid]})")
            global_ids[iid] = cid

            if not text:
                errors.append(f"[{cid}] Empty text for {iid}")
            for bad in ("**", "`", "_", "\n", "->", "=>", "⇄", "--"):
                if bad in text:
                    errors.append(f"[{cid}] Forbidden token {bad!r} in {iid}: {text[:80]}")
            if re.search(r"\bClaude\b", text):
                errors.append(f"[{cid}] Unadapted 'Claude' (use 'Clóde' for PT-BR) in {iid}")

            clen = len(text)
            track_chars += clen
            if kind == "lesson":
                l_lens.append(clen)
                if clen < 260 or clen > 460:
                    errors.append(f"[{cid}] Lesson {iid} char length {clen} outside [260, 460]")
            elif kind == "hint":
                h_lens.append(clen)
                if clen < 120 or clen > 260:
                    errors.append(f"[{cid}] Hint {iid} char length {clen} outside [120, 260]")
            else:
                errors.append(f"[{cid}] Unknown kind {kind!r} for {iid}")

            all_items.append((cid, item))

        missing = expected_all - found_ids
        extra = found_ids - expected_all
        if missing:
            errors.append(f"[{cid}] Missing expected IDs: {sorted(missing)}")
        if extra:
            errors.append(f"[{cid}] Extra unexpected IDs: {sorted(extra)}")

        avg_l = round(sum(l_lens) / max(1, len(l_lens)))
        avg_h = round(sum(h_lens) / max(1, len(h_lens)))
        est_cred = round(track_chars * 0.2011)
        total_chars += track_chars
        total_lessons += len(l_lens)
        total_hints += len(h_lens)
        print(f"{cid.upper():<8} {len(l_lens):>7} {len(h_lens):>6} {len(items):>6} {track_chars:>8,} {avg_l:>6} {avg_h:>6} {est_cred:>18,}")

    print("-" * 88)
    print(f"{'TOTAL':<8} {total_lessons:>7} {total_hints:>6} {len(all_items):>6} {total_chars:>8,} {'-':>6} {'-':>6} {round(total_chars * 0.2011):>18,}")
    print("=" * 88)
    return all_items, errors


def generate_one(api_key: str, cert_id: str, item: dict, out_mp3: Path) -> dict:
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
    last_err = None

    for attempt in range(4):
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
        try:
            with urllib.request.urlopen(req, timeout=75) as resp:
                raw_bytes = resp.read()
                char_cost = resp.headers.get("character-cost")
                break
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="ignore")
            last_err = f"HTTP {e.code}: {body[:260]}"
            if e.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2.5 * (attempt + 1))
                continue
            raise RuntimeError(last_err) from e
        except Exception as e:
            last_err = str(e)
            if attempt < 3:
                time.sleep(2.0 * (attempt + 1))
                continue
            raise

    assert raw_bytes and len(raw_bytes) > 2000, f"Audio too small for {cert_id}/{item['id']}"

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tf.write(raw_bytes)
        raw_path = Path(tf.name)
    try:
        out_mp3.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-i", str(raw_path),
            "-af", "atempo=1.15,highpass=f=65,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ac", "1", "-ar", "44100", "-b:a", "64k",
            str(out_mp3),
        ], check=True)
    finally:
        raw_path.unlink(missing_ok=True)

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(out_mp3)],
        capture_output=True, text=True, check=True,
    )
    dur = round(float(probe.stdout.strip()), 2)
    return {
        "certId": cert_id,
        "id": item["id"],
        "kind": item["kind"],
        "terr": item["terr"],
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


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Generate Mestre Orion Flash v2.5 MP3s for all 10 tracks.")
    parser.add_argument("--validate-only", action="store_true", help="Only validate scripts & print budget without calling API.")
    parser.add_argument("--tracks", nargs="*", default=ALL_TRACKS, help="Subset of track IDs to process.")
    parser.add_argument("--workers", type=int, default=3, help="Concurrent TTS workers (default: 3).")
    parser.add_argument("--max-credits", type=int, default=22000, help="Hard safety cap on cumulative character-cost.")
    parser.add_argument("--force", action="store_true", help="Regenerate even if matching MP3 already exists.")
    args = parser.parse_args(argv)

    all_items, errors = load_and_validate(args.tracks)
    if errors:
        print(f"\nVALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:40]:
            print(f"  X {e}")
        return 1
    print("ALL VOICE SCRIPTS PASSED 100% VALIDATION!")

    if args.validate_only:
        return 0

    api_key = os.environ.get("ELEVENLABS_API_KEY", "").strip()
    if not api_key:
        print("ERROR: ELEVENLABS_API_KEY environment variable is missing.", file=sys.stderr)
        return 1

    manifest: dict[str, dict] = {}
    if MANIFEST_PATH.is_file():
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    pending: list[tuple[str, dict, Path]] = []
    skipped = 0
    for cid, item in all_items:
        out_mp3 = AUDIO_BASE / cid / f"{item['id']}.mp3"
        prev = manifest.get(item["id"])
        h = sha12(item["text"])
        if not args.force and out_mp3.is_file() and out_mp3.stat().st_size > 2000 and prev and prev.get("scriptHash") == h:
            skipped += 1
            continue
        pending.append((cid, item, out_mp3))

    print(f"\nGenerating {len(pending)} clips with {MODEL_ID} (workers={args.workers}, skipped={skipped}, max_credits={args.max_credits:,})...", flush=True)
    if not pending:
        print("Nothing to generate — all MP3s are already up-to-date!")
        return 0

    lock = threading.Lock()
    state = {"done": 0, "credits_spent": 0, "aborted": False, "errors": []}

    def save_manifest():
        MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    def worker(task: tuple[str, dict, Path]):
        cid, item, out_mp3 = task
        with lock:
            if state["aborted"]:
                return
        try:
            rec = generate_one(api_key, cid, item, out_mp3)
        except Exception as exc:
            with lock:
                state["errors"].append(f"{cid}/{item['id']}: {exc}")
                print(f"  [ERR] {cid}/{item['id']}: {exc}", flush=True)
            return

        with lock:
            manifest[item["id"]] = rec
            cost = rec.get("charCost") or 0
            state["credits_spent"] += cost
            state["done"] += 1
            if state["done"] % 10 == 0 or state["done"] == len(pending):
                save_manifest()
                print(
                    f"  [{state['done']:3d}/{len(pending)}] {cid}/{item['id']} "
                    f"({rec['durationSec']}s, cost={cost}) | cumulative_credits={state['credits_spent']:,}",
                    flush=True,
                )
            if state["credits_spent"] >= args.max_credits:
                state["aborted"] = True
                save_manifest()
                print(f"  [SAFETY CAP] Reached {state['credits_spent']:,} >= {args.max_credits:,}, stopping!", flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        list(pool.map(worker, pending))

    save_manifest()

    # Final summary across all manifest items
    by_track: dict[str, dict] = {}
    for rec in manifest.values():
        c = rec["certId"]
        bt = by_track.setdefault(c, {"clips": 0, "chars": 0, "cost": 0, "dur": 0.0, "bytes": 0})
        bt["clips"] += 1
        bt["chars"] += rec.get("chars", 0)
        bt["cost"] += rec.get("charCost") or 0
        bt["dur"] += rec.get("durationSec", 0.0)
        bt["bytes"] += rec.get("sizeBytes", 0)

    print("\n" + "=" * 88)
    print("GENERATION COMPLETE — EXACT ELEVENLABS CREDIT LEDGER")
    print("=" * 88)
    print(f"{'TRACK':<8} {'CLIPS':>6} {'CHARS':>8} {'CREDITS':>9} {'MINUTES':>8} {'SIZE_MB':>8}")
    print("-" * 88)
    g_clips = g_chars = g_cost = g_bytes = 0
    g_dur = 0.0
    for c in ALL_TRACKS:
        if c not in by_track:
            continue
        bt = by_track[c]
        g_clips += bt["clips"]
        g_chars += bt["chars"]
        g_cost += bt["cost"]
        g_dur += bt["dur"]
        g_bytes += bt["bytes"]
        print(f"{c.upper():<8} {bt['clips']:>6} {bt['chars']:>8,} {bt['cost']:>9,} {bt['dur']/60:>8.1f} {bt['bytes']/1024/1024:>8.2f}")
    print("-" * 88)
    print(f"{'TOTAL':<8} {g_clips:>6} {g_chars:>8,} {g_cost:>9,} {g_dur/60:>8.1f} {g_bytes/1024/1024:>8.2f}")
    print(f"This run spent: {state['credits_spent']:,} credits | Errors: {len(state['errors'])}")
    return 1 if (state["errors"] or state["aborted"]) else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
