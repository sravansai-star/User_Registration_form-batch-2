# Deployment Guide

The User Registration System is a Python Flask application served by Gunicorn. It uses **SQLite** for local development and **PostgreSQL** (`DATABASE_URL`) for persistent production deployment.

## Environment Variables
| Variable | Required | Description |
|---|---|---|
| `APP_ENV` | prod | Set to `production` (enables `Secure` HTTPS-only cookies and requires a strong `SECRET_KEY`) |
| `SECRET_KEY` | prod | Long random string (`python -c "import secrets;print(secrets.token_hex(32))"`) |
| `DATABASE_URL` | prod | PostgreSQL connection URI (e.g. `postgresql://...`); overrides local SQLite |
| `DATABASE` | dev | SQLite file path when `DATABASE_URL` is unset (default: `users.db`) |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `ADMIN_NAME` | optional | Auto-creates an initial admin account on startup if not already present (password must satisfy policy) |

---

## Option A – Render.com (Recommended Production Deployment with PostgreSQL)

Render is ideal for this Python/Flask backend and natively provisions a persistent PostgreSQL database alongside the web service via `render.yaml`:

1. Push this repository to GitHub.
2. Sign in at [render.com](https://render.com) with GitHub.
3. Click **New + → Blueprint** and select `sravansai-star/User_Registration_form-batch-2`.
4. Render reads `render.yaml` and automatically creates:
   - **Web Service** (`user-registration-system`) with `gunicorn --chdir src wsgi:app` and `/health` health check.
   - **PostgreSQL Database** (`user-registration-db`) wired to `DATABASE_URL`.
   - `APP_ENV=production` and an auto-generated `SECRET_KEY`.
5. *(Optional)* In the Web Service's **Environment** tab, add `ADMIN_EMAIL` and `ADMIN_PASSWORD` (meeting the strong password policy) to bootstrap an administrator account.
6. Wait for the build and health check to finish, then open the generated `https://*.onrender.com` URL.

> User registrations persist in the managed PostgreSQL database across restarts and redeploys (no ephemeral SQLite storage in production).

---

## Option B – Local Development (SQLite)
```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/app.py
```
Open `http://127.0.0.1:5000/register`.

---

## Option C – Vercel (Serverless + Managed PostgreSQL)

`api/index.py` and `vercel.json` are included for Vercel deployment:

1. Push this repository to GitHub.
2. Import the repository in [vercel.com](https://vercel.com).
3. Add a persistent PostgreSQL database (for example, Neon or Supabase from the Vercel Marketplace, or any external PostgreSQL provider) and configure these **Environment Variables** in Vercel Project Settings:
   - `DATABASE_URL` (or `POSTGRES_URL`): your `postgresql://...` connection URI
   - `SECRET_KEY`: a long random secret string
   - `APP_ENV`: `production`
   - *(Optional)* `ADMIN_EMAIL` and `ADMIN_PASSWORD`
4. Deploy (or Redeploy after setting environment variables).

> Note: Without `DATABASE_URL` / `POSTGRES_URL`, Vercel falls back to `/tmp/users.db` (ephemeral per serverless instance) so the site still loads instead of failing with a read-only filesystem error, but persistent user accounts require a PostgreSQL URL.

---

## Option D – Docker
```bash
cp .env.example .env             # set SECRET_KEY (and optional DATABASE_URL / ADMIN_EMAIL / ADMIN_PASSWORD)
docker compose up --build        # http://localhost:8000
```
For local plain-HTTP Docker testing, leave `APP_ENV=development` or place the container behind an HTTPS reverse proxy when `APP_ENV=production`.

---

## Option E – Any Procfile Host (Railway, Heroku, etc.)
`Procfile` is included: `web: gunicorn --chdir src wsgi:app`. Provision a PostgreSQL add-on (`DATABASE_URL`) and set `APP_ENV=production` and `SECRET_KEY`.

---

## Post-Deployment Verification Smoke Tests
```bash
curl https://<your-url>/health
# Expected: {"database":"postgresql","status":"ok"}

curl -X POST https://<your-url>/api/register \
  -H "Content-Type: application/json" \
  -d '{"full_name":"Demo User","email":"demo@example.com","phone":"9876543210","password":"Str0ng!Pass","confirm_password":"Str0ng!Pass"}'
```
Then open `/register` in a browser, create an account, log in, edit your profile, log out, and verify `/profile` redirects to `/login`.
