"""
app.py - single entry point (FastAPI) for Render / local use.

Mounts the three FastAPI apps and serves the built React UI:

    /api/*       -> api/agents_api.py     (/api/ask, /api/orders, /api/ws ...)
    /dash/*      -> api/dashboard_api.py  (/dash/start, /dash/stop, /dash/status)
    /eda/*       -> api/eda_api.py        (/eda/run-eda)
    /dashboard   -> foodhub-ui/dist       (React Order Dashboard SPA fallback)
    /            -> bakery-tour           (Aryan Bakery interactive home page)

Run locally:  npm --prefix foodhub-ui run build   then   uvicorn app:app --port 7860
Render start: uvicorn app:app --host 0.0.0.0 --port $PORT
"""
import os
import threading
import time
from pathlib import Path

import requests
from fastapi import FastAPI
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
PORT = int(os.getenv("PORT", "7860"))

os.environ.setdefault("EDA_URL", f"http://127.0.0.1:{PORT}/eda/run-eda")
os.environ.setdefault("USE_EMBEDDINGS", "0")

from api.agents_api import app as agents_app
from api.dashboard_api import app as dashboard_app
from api.eda_api import app as eda_app

app = FastAPI(title="FoodHub Command Center")


@app.get("/healthz")
def healthz():
    return {"ok": True}


app.mount("/api", agents_app)
app.mount("/dash", dashboard_app)
app.mount("/eda", eda_app)

DIST = ROOT / "foodhub-ui" / "dist"
if DIST.exists():
    # dashboard at /dashboard: React SPA fallback for direct links
    @app.get("/dashboard")
    @app.get("/dashboard/")
    def dashboard_fallback():
        return FileResponse(DIST / "index.html")

    @app.get("/dashboard/{path:path}")
    def dashboard_spa(path: str):
        return FileResponse(DIST / "index.html")

    # assets at /assets - try React first, then bakery-tour as fallback
    @app.get("/assets/{path:path}")
    def assets_fallback(path: str):
        # Try React assets first
        react_asset = DIST / "assets" / path
        if react_asset.exists():
            return FileResponse(react_asset)
        # Fallback to bakery-tour assets
        bakery_asset = BAKERY / "assets" / path
        if bakery_asset.exists():
            return FileResponse(bakery_asset)
        raise FileNotFoundError(path)

BAKERY = ROOT / "bakery-tour"

@app.get("/favicon.ico")
def favicon():
    return Response(content=b"\x00\x00\x01\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x10\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00", media_type="image/x-icon")

if BAKERY.exists():
    app.mount("/", StaticFiles(directory=BAKERY, html=True), name="home")


def _bootstrap():
    if (ROOT / "processed" / "foodhub.db").exists():
        return
    for _ in range(60):
        try:
            if requests.get(f"http://127.0.0.1:{PORT}/healthz", timeout=2).ok:
                break
        except requests.RequestException:
            pass
        time.sleep(1)
    else:
        return
    try:
        r = requests.post(os.environ["EDA_URL"], timeout=600)
        print(f"[bootstrap] EDA -> HTTP {r.status_code}", flush=True)
    except Exception as e:
        print(f"[bootstrap] EDA failed: {e}", flush=True)


@app.on_event("startup")
def _startup():
    threading.Thread(target=_bootstrap, daemon=True, name="bootstrap").start()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=PORT)