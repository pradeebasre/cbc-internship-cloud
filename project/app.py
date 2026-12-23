# project/app.py  - the Notes API. Run: python project/app.py   then open http://localhost:8000/health
import os, sqlite3
from flask import Flask, jsonify, request, g
DB = os.environ.get("NOTES_DB", "notes.db")
app = Flask(__name__)

def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB); g.db.row_factory = sqlite3.Row
        g.db.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
    return g.db

@app.teardown_appcontext
def close(_e):
    d = g.pop("db", None)
    if d is not None: d.close()

@app.get("/health")
def health():
    db().execute("SELECT 1")
    return jsonify(status="ok", version=os.environ.get("APP_VERSION", "dev"))

@app.get("/notes")
def list_notes():
    return jsonify([dict(r) for r in db().execute("SELECT id, text FROM notes ORDER BY id")])

@app.post("/notes")
def add_note():
    text = str((request.get_json(silent=True) or {}).get("text", "")).strip()
    if not text or len(text) > 500:
        return jsonify(error="text is needed (1 to 500 characters)"), 400
    cur = db().execute("INSERT INTO notes (text) VALUES (?)", (text,)); db().commit()
    return jsonify(id=cur.lastrowid, text=text), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
