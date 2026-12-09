# SkillForge — Complete Learning & Coding Platform

SkillForge is a Django-based learning platform starter containing integrated modules for accounts, courses, lessons, a snippet playground, coding challenge submissions, quizzes, achievements, learning activity, community discussions, certificates, instructor assignments and career profiles.

## Requirements
- Python 3.10+
- pip
- Windows, macOS or Linux

## Run on Windows (PowerShell)
```powershell
cd SkillForge
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

If PowerShell blocks activation, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again.

## Demo content
`python manage.py seed_demo` creates sample courses, challenges, a quiz and achievements. It also creates `demo_instructor` with password `ChangeMe123!`; change or delete this account before sharing the project.

## Main routes
- `/` — public landing page
- `/accounts/register/` — registration
- `/accounts/login/` — sign in
- `/dashboard/` — learner dashboard
- `/courses/` — course catalogue
- `/playground/` — save code snippets
- `/challenges/` — coding challenges
- `/assessments/` — quizzes
- `/community/` — discussions
- `/admin/` — Django administration

## Important implementation notes
- Code snippets and challenge submissions are stored; this starter does **not** execute user-submitted code. Running untrusted code requires a separately isolated runner with resource limits and strong sandboxing. Do not enable execution inside the Django web process.
- Email delivery, SMS, cloud storage, live video, external AI and map services are intentionally not required. No paid API key is needed for local development.
- Certificate and instructor models are present; PDF certificate rendering and full instructor workflows are planned extension points, not claimed as complete features in this release.
- Before deployment, set a strong `SECRET_KEY`, `DEBUG=False`, configure `ALLOWED_HOSTS`, HTTPS, static/media storage and PostgreSQL. Review Django's deployment checklist.

## Tests
```powershell
python manage.py test
python manage.py check
```

## Project structure
Each domain is a separate Django app under the repository root. Shared project configuration is in `skillforge/`; common pages and audit records are in `core/`; templates and assets are in `templates/` and `static/`.


## Generated extension catalog

The `generated_extensions/` directory contains standalone service scaffolds organized by platform domain. They provide reusable in-memory CRUD, validation, import/export, event, and health-check patterns. They are included as expansion scaffolding and are not automatically connected to the Django application. Review and integrate only the services you need. See `docs/LOC_REPORT.txt` for the measured source-line count.
