# Architecture

SkillForge uses a modular Django monolith. Each domain has its own app, model layer, URL configuration, view layer, admin registration, and test suite. Django's built-in authentication and permission framework provides the account foundation. SQLite is configured for zero-service local setup, and PostgreSQL can be selected through a deployment-specific settings override.

## Request flow
1. Browser requests a route.
2. Project URL configuration dispatches to a domain app.
3. View applies authentication, ownership, and enrollment checks where relevant.
4. Django ORM reads or writes domain records (`Course`, `Enrollment`, `Lesson`, `LessonProgress`, `LearningActivity`).
5. Template renders the response using safe filters such as `render_lesson`.

## Course Learning & Progress Flow
- Visitors can browse published courses and open preview lessons (`is_preview=True`).
- Authenticated learners enroll via `POST /courses/<slug>/enroll/`, creating an `Enrollment` and logging a `LearningActivity`.
- Completing a lesson via `POST /courses/<slug>/lessons/<lesson_id>/` records a `LessonProgress` row, recalculates `Enrollment.progress` and `Enrollment.completed`, and logs lesson completion points.

## Security boundaries
- CSRF middleware is enabled.
- Passwords are handled by Django authentication.
- `render_lesson` HTML-escapes all raw text before formatting headings, lists, and code blocks.
- User-owned snippets are filtered by the authenticated owner.
- Challenge submissions are stored only; arbitrary code is not executed.
