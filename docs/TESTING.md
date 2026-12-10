# Testing Guide

Run Django system checks and the complete test suite:

```powershell
python manage.py check
python manage.py test
```

Run tests for a specific app (for example `courses` and `lessons`):

```powershell
python manage.py test courses lessons
```

Every Django app (`accounts`, `analytics`, `assessments`, `career`, `certificates`, `challenges`, `community`, `core`, `courses`, `gamification`, `instructor`, `lessons`, `playground`) includes automated tests in `<app>/tests.py`.
