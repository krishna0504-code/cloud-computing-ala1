import os, sqlite3
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)
DB = os.environ.get("DB_PATH", "notes.db")

def db():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS notes(id INTEGER PRIMARY KEY, text TEXT)")
    return c

PAGE = """<!DOCTYPE html><html><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Cloud Notes</title><style>
body{font-family:system-ui;max-width:600px;margin:30px auto;padding:0 16px;background:#f4f6fb}
h1{color:#4f46e5}form{display:flex;gap:8px}input{flex:1;padding:10px;border:1px solid #ccc;border-radius:8px}
button{background:#4f46e5;color:#fff;border:0;padding:10px 16px;border-radius:8px;cursor:pointer}
li{background:#fff;margin:8px 0;padding:10px;border-radius:8px;display:flex;justify-content:space-between}
a{color:#e11d48;text-decoration:none}</style></head><body>
<h1>☁️ Cloud Notes</h1><p>Hosted on the cloud · data stored in a database</p>
<form method=post action=/add><input name=text placeholder="Write a note" required><button>Add</button></form>
<ul>{% for n in notes %}<li>{{n[1]}} <a href="/delete/{{n[0]}}">delete</a></li>{% endfor %}</ul></body></html>"""

@app.route("/")
def home():
    return render_template_string(PAGE, notes=db().execute("SELECT * FROM notes ORDER BY id DESC").fetchall())

@app.route("/add", methods=["POST"])
def add():
    c = db(); c.execute("INSERT INTO notes(text) VALUES(?)", (request.form["text"],)); c.commit()
    return redirect("/")

@app.route("/delete/<int:i>")
def delete(i):
    c = db(); c.execute("DELETE FROM notes WHERE id=?", (i,)); c.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
