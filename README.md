# Job Tracker

A web app to track job and internship applications in one place. Every user sees **only their own data**.

**Live demo:** https://job-tracker-dpji.onrender.com
*(Free hosting, so the first load can take about a minute.)*

## Features
- Sign up, log in, log out
- Add, edit, delete applications; filter by status
- Dashboard with status counts and a chart
- Per-user data isolation (queries filtered by logged-in user, other users' records return 404)
- Admin panel with a user activity view

## Tech stack
Django, Python, Bootstrap 5, Chart.js, SQLite (local) / PostgreSQL (production), Gunicorn, WhiteNoise, Render.

## Run locally
```bash
git clone https://github.com/RajanDS0311/Job-tracker.git
cd Job-tracker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```