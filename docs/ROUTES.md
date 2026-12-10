# URL Routes Reference

| Path | Route Name | Auth Required | Purpose |
|---|---|---|---|
| `/` | `home` | No | Public landing page |
| `/dashboard/` | `dashboard` | Yes | Learner dashboard & enrolled courses |
| `/accounts/register/` | `register` | No | New learner registration |
| `/accounts/login/` | `login` | No | Sign in |
| `/accounts/profile/` | `profile` | Yes | Edit learner profile |
| `/courses/` | `courses` | No | Published course catalogue |
| `/courses/<slug>/` | `course_detail` | No | Course detail & lesson syllabus |
| `/courses/<slug>/enroll/` | `course_enroll` | Yes | Enroll in a course |
| `/courses/<slug>/lessons/<lesson_id>/` | `course_lesson` | Enrolled / Preview | Lesson reader & completion |
| `/lessons/` | `lessons` | Yes | Lessons directory with completion status |
| `/playground/` | `playground` | Yes | Saved code snippets |
| `/challenges/` | `challenges` | No | Coding challenge catalogue |
| `/assessments/` | `assessments` | Yes | Quizzes & attempts |
| `/community/` | `community` | Yes | Discussions & comments |
