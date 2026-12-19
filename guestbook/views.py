from flask import Blueprint, redirect, render_template, request, url_for

from .db import get_db

bp = Blueprint("guestbook", __name__)


@bp.get("/")
def index():
    entries = get_db().execute(
        "SELECT id, name, message, created_at FROM entry ORDER BY id DESC"
    ).fetchall()
    return render_template("index.html", entries=entries)


@bp.post("/")
def sign():
    name = request.form.get("name", "").strip()
    message = request.form.get("message", "").strip()
    if name and message:
        db = get_db()
        db.execute("INSERT INTO entry (name, message) VALUES (?, ?)", (name, message))
        db.commit()
    return redirect(url_for("guestbook.index"))


@bp.get("/health")
def health():
    count = get_db().execute("SELECT COUNT(*) FROM entry").fetchone()[0]
    return {"ok": True, "entries": count}
