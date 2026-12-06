"""Vercel entry point. Vercel looks for a WSGI object named `app` in this file."""
import os
import sys

# On Vercel the filesystem is read-only except /tmp, so keep the SQLite file there.
if os.environ.get("VERCEL"):
    os.environ.setdefault("DATABASE", "/tmp/users.db")
    os.environ.setdefault("APP_ENV", "production")

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from app import create_app  # noqa: E402

app = create_app()
