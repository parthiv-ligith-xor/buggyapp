# BuggyBoard

A deliberately imperfect Django task tracker for practicing code review and
debugging. It uses SQLite and Django's built-in templates; no frontend build
tools or external services are needed.

## Run locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python run.py
```

`run.py` applies migrations, starts Django, and opens the task board in your
default browser. On a fresh database, migrations add 25 quirky sample tasks.
To start the server without opening a browser, use `python manage.py runserver`.

## Intended behavior

Use this as the product brief when debugging the project:

- The dashboard shows correct open, completed, and completion-percentage totals.
- Search is case-insensitive and matches task titles and descriptions.
- The status filter shows only the requested open or completed tasks.
- Higher-priority tasks appear before lower-priority tasks.
- Newer tasks appear before older tasks when priorities are equal.
- Tasks can be created, completed/reopened, and deleted from the interface.
- An empty task list has a completion percentage of zero.

The test suite includes checks for this brief. Some are expected to fail in the
starter project; that is intentional.

## Tests

```powershell
python manage.py test
```
