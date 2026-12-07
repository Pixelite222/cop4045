from datetime import datetime
from pathlib import Path
import csv
import os
import re
import threading

from flask import Flask, redirect, render_template, request, session, url_for


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "development-comment-board-key")

DATA_DIR = Path(__file__).resolve().parent
COMMENTS_FILE = DATA_DIR / "comments.csv"
CSV_FIELDS = ["username", "datetime", "comment", "hashtags"]
csv_lock = threading.Lock()
HASHTAG_PATTERN = re.compile(r"#([A-Za-z0-9_]+)", re.UNICODE)


def ensure_comments_file():
    if not COMMENTS_FILE.exists():
        with COMMENTS_FILE.open("w", newline="", encoding="utf-8") as file:
            csv.DictWriter(file, fieldnames=CSV_FIELDS).writeheader()


def extract_hashtags(comment):
    hashtags = []
    for hashtag in HASHTAG_PATTERN.findall(comment):
        normalized = hashtag.lower()
        if normalized not in [existing.lower() for existing in hashtags]:
            hashtags.append(hashtag)
    return hashtags


def comment_parts(comment):
    parts = []
    start = 0

    for match in HASHTAG_PATTERN.finditer(comment):
        prefix = comment[start:match.start()]
        if prefix:
            parts.append((prefix, False))

        line_start = comment.rfind("\n", 0, match.start()) + 1
        if comment[line_start:match.start()].strip():
            parts.append(("\n", False))

        parts.append((match.group(), True))
        start = match.end()

    if start < len(comment):
        parts.append((comment[start:], False))

    return parts


app.jinja_env.globals["comment_parts"] = comment_parts


def read_comments():
    ensure_comments_file()
    with csv_lock:
        with COMMENTS_FILE.open("r", newline="", encoding="utf-8") as file:
            comments = list(csv.DictReader(file))
    return sorted(
        comments,
        key=lambda comment: comment.get("datetime", ""),
        reverse=True,
    )


def search_comments(text="", username=""):
    text = text.strip().lower()
    username = username.strip().lower()
    results = []

    for comment in read_comments():
        comment_text = comment.get("comment", "").lower()
        comment_username = comment.get("username", "").lower()
        if text and text not in comment_text:
            continue
        if username and username not in comment_username:
            continue
        results.append(comment)

    return results


def add_comment(username, comment):
    ensure_comments_file()
    hashtags = extract_hashtags(comment)
    row = {
        "username": username,
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "comment": comment,
        "hashtags": " ".join(f"#{hashtag}" for hashtag in hashtags),
    }

    with csv_lock:
        with COMMENTS_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writerow(row)

    return row


@app.route("/", methods=["GET", "POST"])
def index():
    error = None

    if request.method == "POST":
        if "search" in request.form:
            text = request.form.get("search_text", "").strip()
            username = request.form.get("search_username", "").strip()
            return redirect(
                url_for("search", text=text, username=username)
            )

        username = session.get("username", "").strip()
        if not username:
            username = request.form.get("username", "").strip()
        comment = request.form.get("comment", "").strip()

        if not username:
            error = "Please enter a username."
        elif not comment:
            error = "Please enter a comment."
        else:
            session["username"] = username
            add_comment(username, comment)
            return redirect(url_for("index"))

    return render_template("index.html", comments=read_comments(), error=error)


@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "POST":
        text = request.form.get("search_text", "").strip()
        username = request.form.get("search_username", "").strip()
        return redirect(
            url_for("search", text=text, username=username)
        )

    text = request.args.get("text", "").strip()
    username = request.args.get("username", "").strip()
    results = search_comments(text=text, username=username)
    return render_template(
        "search.html",
        results=results,
        text=text,
        username=username,
    )


if __name__ == "__main__":
    app.run(debug=True)
