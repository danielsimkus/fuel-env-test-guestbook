# Guestbook

A tiny Flask guestbook backed by SQLite. Visitors sign it from the home page.

## Requirements

- Python 3.10+

## Getting started

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt

flask --app guestbook init-db     # creates instance/guestbook.sqlite with two sample entries
flask --app guestbook run --port 5000
```

Open http://127.0.0.1:5000. `init-db` drops and recreates the tables, so only run it once (or when you want a clean slate).

`GET /health` returns `{"ok": true, "entries": <count>}`.

## Tests

```sh
pytest
```
