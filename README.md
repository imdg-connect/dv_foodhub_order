# FoodHub Command Center

Multi-agent analytics over FoodHub orders: ask questions in plain English, see generated graphs,
and watch a live dashboard (React + Vite, FastAPI, SQLite).

## Quick local deployment (Windows PowerShell)

```powershell
# 1️⃣  Build the React UI
cd foodhub-ui
npm ci
npm run build   # → `vite build`

# 2️⃣  Start the FastAPI + React server
cd ..                     # back to project root
python -m uvicorn app:app --host 0.0.0.0 --port 7860
```

After starting, open:

| URL | What you see |
|-----|-------------|
| `http://localhost:7860/` | **Aryan Bakery interactive tour** – smooth scroll, “Order Dashboard” link |
| `http://localhost:7860/bakery/` | Same – explicit bakery URL |
| `http://localhost:7860/dashboard/` | **React analytics dashboard** – live order status, AI query panel |

## All-in‑one script (Windows PowerShell)

Run once to build + start:

```powershell
# Path: D:\Workspace\A-Websites\PRJ_Foodhub_Chatbot\dv_foodhub_order
.\start.ps1
```

*(Or copy the two‑line manual steps above.)*

## Docker deployment

```bash
# From the project root (Dockerfile already exists)
docker build -t foodhub-command-center .
docker run -p 7860:7860 foodhub-command-center
```

The container exposes port **7860** and serves both the API and the UI.

## Render.com (Web Service)

1. **New Web Service** → connect your Git repo.
2. **Build Command**: `docker build -t $IMAGE .` (or leave blank if using Dockerfile).
3. **Start Command**: `uvicorn app:app --host 0.0.0.0 --port $PORT`
4. **Environment variable**: `PORT=7860` (Render injects `$PORT` automatically).

The `/dashboard` route is a FastAPI fallback that renders `foodhub-ui/dist/index.html`,
so direct URL refresh works.

## Railway / Fly.io / Heroku

Same as Render: set the start command to `python -m uvicorn app:app --port $PORT`
and expose port 7860. The `/dashboard` fallback ensures `/dashboard/` loads the UI on refresh.

---

### Files you may want to tweak

| File | What it controls |
|------|-----------------|
| `app.py` | Mount points: `/`, `/bakery/`, `/dashboard`, `/api/`, `/dash/` |
| `foodhub-ui/vite.config.js` | Proxy `/api/` → `127.0.0.1:7860` and `/dash/` → `127.0.0.1:7862` |
| `bakery-tour/index.html` | Interactive tour – scroll speed, loader, title/logo text |
| `foodhub-ui/src/App.jsx` | Dashboard layout + navigation between dashboard & bakery |
| `foodhub-ui/src/Home.jsx` | Redirects root `/` → `/bakery/` inside the React app |
