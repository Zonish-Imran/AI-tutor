# Sage — Django AI Tutor

A focused learning management system where instructors publish courses and material, students enroll, and everyone can use a course-aware AI tutor.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Set `OPENAI_API_KEY` to enable personalized answers. Without it, the app runs in local demo mode so the complete UI remains usable.

Visit `http://127.0.0.1:8000/`. Use `/admin/` to manage users and courses.
