# SkillForge — Complete Learning & Coding Platform

SkillForge is a Django-based learning platform containing integrated modules for accounts, courses, lessons, a snippet playground, coding challenge submissions, quizzes, achievements, learning activity, community discussions, certificates, instructor assignments, and career profiles.

## Requirements
- Python 3.10+
- pip
- Windows, macOS, or Linux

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

## Demo content & Course Curriculum
`python manage.py seed_demo` creates three published courses—**Python Foundations**, **Web Development Essentials**, and **Data Structures**—with **12 detailed lessons per course** (36 lessons total), plus sample challenges, a quiz, and achievements. It also creates `demo_instructor` with password `ChangeMe123!`; change or delete this account before sharing the project.

### Learning flow
1. Browse courses at `/courses/` and inspect a course syllabus (Lesson 1 of each course is available as a free preview).
2. Click **Enroll now** to enroll and unlock all 12 lessons in the course.
3. Click **Start learning** or any lesson link to open `/courses/<slug>/lessons/<id>/`.
4. Read the structured lesson content and click **Mark lesson complete** (or **Complete & next →**) to update your course progress bar, completion status, and learning activity timeline.

## Main routes
- `/` — public landing page
- `/accounts/register/` — registration
- `/accounts/login/` — sign in
- `/dashboard/` — learner dashboard with enrolled course progress links
- `/courses/` — course catalogue
- `/courses/<slug>/` — course detail & syllabus
- `/courses/<slug>/lessons/<lesson_id>/` — interactive lesson reader & progress tracking
- `/lessons/` — full lessons directory
- `/playground/` — save code snippets
- `/challenges/` — coding challenges
- `/assessments/` — quizzes
- `/community/` — discussions
- `/admin/` — Django administration

## Important implementation notes
- Code snippets and challenge submissions are stored; this starter does **not** execute user-submitted code. Running untrusted code requires a separately isolated runner with resource limits and strong sandboxing.
- Email delivery, SMS, cloud storage, live video, external AI, and map services are intentionally not required. No paid API key is needed for local development.
- Before deployment, set a strong `SECRET_KEY`, `DEBUG=False`, configure `ALLOWED_HOSTS`, HTTPS, static/media storage, and PostgreSQL.

## Tests
```powershell
python manage.py test
python manage.py check
```

## Project structure
Each domain is a separate Django app under the repository root. Shared project configuration is in `skillforge/`; common pages and audit records are in `core/`; templates and assets are in `templates/` and `static/`.
