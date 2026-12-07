<!-- CD localhost deployment test -->
<!-- This is a major (breaking change) update -->
<!-- This is a feature update -->
<!-- This is a bug fix -->
# EE 471 Week 10 Task 2

A Django 6.0 polls application built through [parts 1–7 of the Django tutorial](https://docs.djangoproject.com/en/6.0/intro/tutorial01/).

## Run locally

Use Python 3.12 or newer. From this repository in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py seed_demo
.\.venv\Scripts\python.exe manage.py runserver
```

Open `http://127.0.0.1:8000/polls/` to view open polls. To manage questions and choices at `http://127.0.0.1:8000/admin/`, first run `manage.py createsuperuser` with the same Python executable. Set `DJANGO_SECRET_KEY` before running the server if you want admin login sessions to survive a restart.

## Demonstrate HTTP requests

With the server running, open another PowerShell terminal. Replace `1` with the poll ID printed by `seed_demo`.

```powershell
curl.exe -i http://127.0.0.1:8000/polls/
curl.exe -i http://127.0.0.1:8000/polls/1/
curl.exe -i http://127.0.0.1:8000/polls/1/results/
```

Import `Polls.postman_collection.json` into Postman and run the collection in order. It finds the seeded question, reads its current total, submits a vote with Django’s CSRF cookie and form token, and verifies that the total increased by one. The same collection runs locally with the Postman CLI:

```powershell
postman collection run .\Polls.postman_collection.json
```

## Run the tests

```powershell
.\.venv\Scripts\python.exe manage.py test
```
