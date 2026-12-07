# User Registration System

Software Engineering – Activity/Project-Based Learning (PBL) project  
II Year B.Tech I Sem, CSE (AI&ML) · Vasireddy Venkatadri International Technological University · 2026-27  
Guide: Mr. T. Niranjan, M.Tech (Ph.D), Assistant Professor

A full-stack web application where a visitor registers an account (full name, email, phone number, password, and confirmation), the server validates all inputs, enforces unique email addresses, stores salted password hashes, and lets registered users log in, view and edit their profile, and log out. Administrators have an authenticated, role-restricted panel to review accounts, update account status, and inspect audit logs.

## Team
| Regd. No | Name |
|---|---|
| 2025DAMBT10662 | Gundala Gopi Raju |
| 2025DAMBT10663 | Gundarapu Immanial Das |
| 2025DAMBT10664 | Gunji Durga Prasadu |
| 2025DAMBT10665 | Gunji Sravan Sai (Team Leader) |
| 2025DAMBT10666 | Gurram Srija |

## Project Objectives
- Provide a clean, responsive registration form with clear validation feedback.
- Validate required fields, email format, phone format, password policy, and password confirmation on the server.
- Prevent duplicate email registrations via normalized lookup and a database `UNIQUE` constraint.
- Store only one-way salted password hashes (never plaintext passwords).
- Support secure session-based login, logout, profile viewing/editing, and role-restricted admin management.

## Repository Structure
```
├── api/
│   ├── index.py                                          # Vercel serverless WSGI entry point
│   ├── API_DOCUMENTATION.md                              # REST/JSON API reference
│   └── openapi.yaml                                      # OpenAPI 3.0.3 specification
├── database/
│   ├── schema.sql                                        # Relational schema (users, profiles, audit_logs, verification_tokens)
│   └── DATABASE_SETUP.md                                 # SQLite & PostgreSQL setup and backup guide
├── docs/
│   ├── User_Registration_System_Project_Report.pdf       # Project report (PDF)
│   ├── User_Registration_System_Project_Report.docx      # Project report (DOCX)
│   └── User_Registration_System_Presentation.pptx        # Project presentation (PPTX)
├── src/
│   ├── app.py                                            # Flask application, validation, auth, and JSON APIs
│   ├── db.py                                             # Dual SQLite / PostgreSQL database abstraction
│   ├── wsgi.py                                           # Production Gunicorn WSGI entry point
│   ├── static/
│   │   ├── css/style.css                                 # Responsive UI styles
│   │   └── js/main.js                                    # Password visibility toggle & live policy hints
│   └── templates/                                        # Jinja2 HTML templates (base, register, login, profile, admin, error)
├── tests/
│   └── test_app.py                                       # 24 automated pytest tests (TC01–TC12 + security & API)
├── .github/workflows/ci.yml                              # GitHub Actions CI test pipeline
├── .env.example
├── .gitignore
├── DEPLOYMENT.md
├── Dockerfile
├── Procfile
├── README.md
├── render.yaml                                           # Render Blueprint (Web Service + PostgreSQL)
├── requirements.txt
├── TESTING.md
└── vercel.json                                           # Vercel routing & function bundle config
```

## Technology Stack
- **Frontend**: HTML5, CSS3, Vanilla JavaScript (Jinja2 templates)
- **Backend**: Python 3.12+, Flask 3, Gunicorn
- **Database**: SQLite (local development) & PostgreSQL via `psycopg` (production)
- **Security**: Werkzeug salted password hashing, parameterized SQL, `HttpOnly`/`SameSite` session cookies, CSRF tokens on authenticated forms, sliding-window rate limiting
- **Testing**: `pytest` (24 automated tests)

## Installation & Local Execution
```bash
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/app.py
```
Open `http://127.0.0.1:5000/register` in your browser.

To create an administrator account locally:
```bash
flask --app src/app create-admin
```
Or configure `ADMIN_EMAIL`, `ADMIN_PASSWORD`, and `ADMIN_NAME` in `.env` (see [`.env.example`](.env.example)).

## Database Setup
- **Local**: Runs automatically with SQLite (`users.db` by default).
- **Production**: Set `DATABASE_URL=postgresql://...` for persistent PostgreSQL storage.
- See [`database/DATABASE_SETUP.md`](database/DATABASE_SETUP.md) and [`database/schema.sql`](database/schema.sql).

## API Documentation
- Markdown Reference: [`api/API_DOCUMENTATION.md`](api/API_DOCUMENTATION.md)
- OpenAPI 3 Specification: [`api/openapi.yaml`](api/openapi.yaml)

## Testing
```bash
python -m pytest tests -v
```
See [`TESTING.md`](TESTING.md) for the mapping to report test cases `TC01`–`TC12`.

## Deployment
Both **Render** (`render.yaml` with managed PostgreSQL) and **Vercel** (`vercel.json` + `api/index.py` with `DATABASE_URL` / `POSTGRES_URL`) are configured. See [`DEPLOYMENT.md`](DEPLOYMENT.md) for step-by-step instructions.

## Known Limitations (Academic Prototype)
Email verification delivery, password reset links, and multi-factor authentication are documented as future enhancements in the project report (`verification_tokens` is included in the schema as preparation).
