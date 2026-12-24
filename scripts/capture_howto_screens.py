#!/usr/bin/env python3
"""
Captures 7 crisp 1280x720 real screenshots of CertLegend (artifacts/gail_empires_aoe_preview.html)
along with exact DOM bounding boxes of key UI elements for animated golden callouts in the
"Como Jogar com Mestre Orion" walkthrough video.
"""
from __future__ import annotations

import functools
import http.server
import json
import socketserver
import threading
import time
from datetime import date, timedelta
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SERVE_DIR = ROOT / "artifacts"
OUT_DIR = ROOT / "media_inputs" / "howto_v1" / "screens"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_local_server() -> tuple[socketserver.TCPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(SERVE_DIR))
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, port


def get_rects(page, selectors: dict[str, str]) -> dict[str, list[float]]:
    out = {}
    for key, sel in selectors.items():
        box = page.evaluate(
            """(s) => {
                const el = document.querySelector(s);
                if (!el) return null;
                const r = el.getBoundingClientRect();
                if (r.width <= 0 || r.height <= 0) return null;
                return [Math.round(r.left), Math.round(r.top), Math.round(r.right), Math.round(r.bottom)];
            }""",
            sel,
        )
        if box:
            out[key] = box
    return out


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    srv, port = start_local_server()
    base_url = f"http://127.0.0.1:{port}/gail_empires_aoe_preview.html"
    meta: dict[str, dict] = {}

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                executable_path="/usr/bin/google-chrome",
                headless=True,
                args=["--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage"],
            )
            context = browser.new_context(
                viewport={"width": 1280, "height": 720},
                device_scale_factor=1,
                service_workers="block",
            )
            page = context.new_page()
            # Allow local server, Tailwind CDN (gstatic) & Google Fonts; block Firebase/Analytics calls
            def filter_route(route):
                url = route.request.url
                if (
                    url.startswith(f"http://127.0.0.1:{port}")
                    or url.startswith("data:")
                    or url.startswith("blob:")
                    or "tailwindcss" in url
                    or "fonts.googleapis.com" in url
                    or "fonts.gstatic.com" in url
                ):
                    route.continue_()
                else:
                    route.abort()

            page.route("**/*", filter_route)

            page.goto(base_url, wait_until="load", timeout=45000)
            page.wait_for_timeout(1800)

            # Skip intro cinema cleanly to reach Welcome Portal
            page.click("#btn-intro-skip", force=True)
            page.wait_for_timeout(700)

            # 1. PORTAL WELCOME SCREEN
            page.screenshot(path=str(OUT_DIR / "01_portal.png"))
            meta["01_portal"] = get_rects(page, {
                "google_btn": "#btn-portal-google",
                "trails_nav": "#btn-portal-nav-trails",
                "avatar_btn": "#btn-portal-guest-forge",
                "certs_btn": "#btn-portal-guest-certs",
            })
            print("  📸 Captured 01_portal.png", meta["01_portal"])

            # 2. SALÃO DOS REINOS (17 TRILHAS · 4 PROVEDORES) via Demo button so campaign launch works without Firebase login!
            page.click("#btn-portal-demo")
            page.wait_for_timeout(700)
            # Filter AWS so all 4 provider pills + 3 AWS cards + the entire bottom launch bar fit cleanly inside 1280x720!
            page.click("#trails-filter-aws")
            page.wait_for_timeout(500)
            page.evaluate("""() => {
                const card = document.querySelector('[data-cert-id="aws_saa"]') || document.querySelector('#trails-grid [data-cert-id]');
                if (card) card.click();
            }""")
            page.wait_for_timeout(400)
            page.evaluate("() => document.getElementById('toast-bar')?.classList.add('hidden')")
            page.wait_for_timeout(200)
            page.screenshot(path=str(OUT_DIR / "02_trails.png"))
            meta["02_trails"] = get_rects(page, {
                "filter_all": "#trails-filter-all",
                "filter_aws": "#trails-filter-aws",
                "filter_az": "#trails-filter-azure",
                "start_btn": "#btn-start-campaign",
                "real_exam_btn": "#btn-start-exam-real",
                "grid": "#trails-grid",
            })
            print("  📸 Captured 02_trails.png", meta["02_trails"])

            # 3. BRIEFING DO MESTRE ORION (AULAS EM PORTUGUÊS)
            page.click("#btn-start-campaign")
            page.wait_for_timeout(1200)
            page.evaluate("() => document.getElementById('toast-bar')?.classList.add('hidden')")
            page.wait_for_timeout(400)
            page.screenshot(path=str(OUT_DIR / "03_briefing.png"))
            meta["03_briefing"] = get_rects(page, {
                "brief_panel": "#briefing-modal .rts-panel",
                "play_audio": "#btn-brief-play",
                "start_battle": "#btn-enter-battle",
                "tabs": "#brief-lesson-tabs",
            })
            print("  📸 Captured 03_briefing.png", meta["03_briefing"])

            # 4. ARENA DE BATALHA + TRADUÇÃO EN/PT + DEBRIEF TUTOR IA
            page.click("#btn-enter-battle")
            page.wait_for_timeout(1100)
            page.evaluate("""() => {
                const opt = document.querySelector('#options-grid button');
                if (opt) opt.click();
            }""")
            page.wait_for_timeout(300)
            page.click("#btn-fire")
            page.wait_for_timeout(900)
            page.evaluate("() => document.getElementById('toast-bar')?.classList.add('hidden')")
            page.screenshot(path=str(OUT_DIR / "04_battle.png"))
            meta["04_battle"] = get_rects(page, {
                "translate_btn": "#btn-toggle-translate",
                "debrief_box": "#debrief-box",
                "options_grid": "#options-grid",
                "hud_bar": "#wave-crest",
                "boss_card": "#boss-card-stage",
            })
            print("  📸 Captured 04_battle.png", meta["04_battle"])

            # 5. MODO PROVA REAL (CRONÔMETRO + MARCAR REVISÃO + MAPA)
            page.click("#btn-back-portal")
            page.wait_for_timeout(700)
            page.click("#btn-start-exam-real")
            page.wait_for_timeout(1100)
            page.evaluate("() => document.getElementById('toast-bar')?.classList.add('hidden')")
            page.screenshot(path=str(OUT_DIR / "05_exam_real.png"))
            meta["05_exam_real"] = get_rects(page, {
                "exam_bar": "#exam-real-bar",
                "timer_pill": "#exam-timer-pill",
                "flag_btn": "#btn-exam-flag",
                "grid_btn": "#btn-exam-grid",
                "finish_btn": "#btn-exam-finish",
            })
            print("  📸 Captured 05_exam_real.png", meta["05_exam_real"])

            # 6. RADAR DE PRONTIDÃO + PLANO DE ESTUDOS POR DATA
            target_dt = (date.today() + timedelta(days=30)).isoformat()
            page.click("#btn-top-radar")
            page.wait_for_timeout(700)
            page.evaluate(f"""() => {{
                const inp = document.getElementById('radar-exam-date');
                if (inp) {{
                    inp.value = '{target_dt}';
                    inp.dispatchEvent(new Event('change', {{ bubbles: true }}));
                }}
            }}""")
            page.wait_for_timeout(600)
            page.screenshot(path=str(OUT_DIR / "06_radar.png"))
            meta["06_radar"] = get_rects(page, {
                "gauge": "#radar-gauge-box",
                "study_plan": "#radar-study-plan-box",
                "surgical_btn": "#btn-radar-surgical",
                "srs_btn": "#btn-radar-srs",
            })
            print("  📸 Captured 06_radar.png", meta["06_radar"])

            # 7. CARTÃO LINKEDIN + DUELO + CONQUISTAS
            page.click("#btn-close-radar")
            page.wait_for_timeout(400)
            page.click("#btn-back-portal")
            page.wait_for_timeout(600)
            page.click("#btn-trails-card")
            page.wait_for_timeout(800)
            page.screenshot(path=str(OUT_DIR / "07_master_card.png"))
            meta["07_master_card"] = get_rects(page, {
                "canvas": "#master-card-canvas",
                "dl_btn": "#btn-card-download",
                "copy_btn": "#btn-card-copy-post",
            })
            print("  📸 Captured 07_master_card.png", meta["07_master_card"])

            browser.close()
    finally:
        srv.shutdown()

    meta_path = OUT_DIR.parent / "screens_meta.json"
    meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    print(f"✅ All 7 HD screenshots + DOM rects saved to {OUT_DIR}")


if __name__ == "__main__":
    main()
