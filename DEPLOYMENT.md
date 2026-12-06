# Deployment Guide

The app is a Flask service served by Gunicorn, with SQLite storage. Pick **one** option.

## Required environment variables
| Variable | Required | Description |
|---|---|---|
| `APP_ENV` | prod | Set to `production` (enables HTTPS-only cookies; refuses to start without `SECRET_KEY`) |
| `SECRET_KEY` | prod | Long random string. Generate: `python -c "import secrets;print(secrets.token_hex(32))"` |
| `DATABASE` | no | SQLite file path (default `users.db`; Docker uses `/data/users.db`) |
| `ADMIN_EMAIL`, `ADMIN_PASSWORD`, `ADMIN_NAME` | no | If set, an admin account is created on first start (password must meet the policy) |

## Option A – Local (development)
```bash
pip install -r requirements.txt
cd src && python app.py          # http://127.0.0.1:5000
```

## Option B – Docker (any server / laptop)
```bash
cp .env.example .env             # set SECRET_KEY (and ADMIN_EMAIL / ADMIN_PASSWORD)
docker compose up --build        # http://localhost:8000
```
Data persists in the `userdata` volume. In production mode cookies are `Secure` (HTTPS-only), so for plain-HTTP
local testing use Option A, or put the container behind an HTTPS proxy.

## Option C – Render.com (free, from this GitHub repo)
1. Sign in at render.com with GitHub → **New + → Blueprint** → select this repository.
2. Render reads `render.yaml`, builds, generates `SECRET_KEY`, and starts Gunicorn.
3. Add `ADMIN_EMAIL` / `ADMIN_PASSWORD` in the service's *Environment* tab to create the admin.
4. Open the public URL; health check is `/health`.

> Free Render instances have an ephemeral disk, so the SQLite file resets on redeploy. That is fine for a demo.
> For lasting data, attach a persistent disk and set `DATABASE=/var/data/users.db`, or move to PostgreSQL (future enhancement).

## Option D – Any Procfile host (Railway, Heroku, etc.)
`Procfile` is included: `web: gunicorn --chdir src wsgi:app`. Set `APP_ENV` and `SECRET_KEY`.

## Smoke test after deployment
```bash
curl https://<your-url>/health                       # {"status":"ok"}
curl -X POST https://<your-url>/api/register -H "Content-Type: application/json" \
  -d '{"full_name":"Demo User","email":"demo@example.com","password":"Str0ng!Pass","confirm_password":"Str0ng!Pass"}'
```
Then open `/register`, register, log in, view the profile, and log out.

## Backup
Back up the SQLite file regularly (`sqlite3 users.db ".backup backup.db"`) and store it away from the server.

## Continuous Integration
`.github/workflows/ci.yml` runs the pytest suite on every push.
