# User Registration System

Software Engineering – Activity/Project-Based Learning (PBL) project  
II Year B.Tech I Sem, CSE (AI&ML) · Vasireddy Venkatadri International Technological University · 2026-27  
Guide: Mr. T. Niranjan, M.Tech (Ph.D), Assistant Professor

A web application where a visitor registers an account (name, email, phone, password), the server validates the data,
rejects duplicate emails, stores a **hashed** password, and registered users can log in, view their profile and log out.
Administrators have a role-restricted account-management view.

## Team
| Regd. No | Name |
|----------|------|
| 2025DAMBT10662 | Gundala Gopi Raju |
| 2025DAMBT10663 | Gundarapu Immanial Das |
| 2025DAMBT10664 | Gunji Durga Prasadu |
| 2025DAMBT10665 | Gunji Sravan Sai (Team Leader) |
| 2025DAMBT10666 | Gurram Srija |

## Repository structure
```
├── docs/
│   ├── User_Registration_System_Project_Report.docx      # 1. PBL project documentation
│   └── User_Registration_System_Presentation.pptx        # 2. Project presentation
├── src/
│   ├── app.py                                            # 3. Source code (Flask app + JSON API)
│   └── templates/                                        #    HTML pages
├── api/
│   ├── API_DOCUMENTATION.md                              # 4. APIs developed
│   └── openapi.yaml                                      #    OpenAPI 3 specification
├── tests/test_app.py                                     # pytest cases mapped to TC01–TC12 of the report
├── DEPLOYMENT.md  TESTING.md                             # deployment guide, test cases
├── Dockerfile  docker-compose.yml  Procfile  render.yaml # deployment configs
├── .github/workflows/ci.yml                              # automated tests on every push
├── .env.example  requirements.txt
└── README.md
```

## Tech stack
HTML5/CSS3 · Python Flask · SQLite · Werkzeug password hashing · pytest · Git/GitHub

## Run locally
```bash
pip install -r requirements.txt
cd src
python app.py                      # open http://127.0.0.1:5000/register
```
Create an administrator (controlled setup): `cd src && flask --app app create-admin`  
Configuration via environment variables: `SECRET_KEY`, `DATABASE`, `FLASK_DEBUG`.

## Deploy
Docker, Render and Procfile configs are included - see [`DEPLOYMENT.md`](DEPLOYMENT.md).

## Run tests
```bash
python -m pytest tests -q        # 16 tests; see TESTING.md
```

## Key features
- Server-side validation (required fields, email format, phone, strong password, confirmation match)
- Unique email enforced in the app **and** by a database `UNIQUE` constraint
- Passwords stored only as salted hashes; parameterized SQL (SQL-injection safe)
- Session-based login/logout, protected profile, role-restricted admin pages
- JSON API – see [`api/API_DOCUMENTATION.md`](api/API_DOCUMENTATION.md)

## Known limitations (prototype)
No email verification, password reset, MFA, CSRF tokens or rate limiting yet — listed as future enhancements in the report.

## AI assistance
AI tools (Claude) were used to help generate the code snippets, API design, tests and documentation in this repository.
