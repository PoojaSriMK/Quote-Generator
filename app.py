from flask import Flask, render_template, redirect, url_for, flash
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)
app.secret_key = "quote-secret-key"

DB_NAME = "quotes.db"

# Create table if not exists
def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.execute('''
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            fetched_at TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

def get_history():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cur = conn.execute("SELECT * FROM quotes ORDER BY id DESC LIMIT 10")
    rows = cur.fetchall()
    conn.close()
    return rows

def save_quote(text, author):
    conn = sqlite3.connect(DB_NAME)
    try:
        conn.execute(
            "INSERT INTO quotes (text, author, fetched_at) VALUES (?, ?, ?)",
            (text, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # Duplicate quote - do not save again
        return False
    finally:
        conn.close()

@app.route('/')
def home():
    history = get_history()
    latest = history[0] if history else None
    return render_template('index.html', latest=latest, history=history)

@app.route('/new')
def new_quote():
    try:
        response = requests.get("https://dummyjson.com/quotes/random", timeout=5)
        response.raise_for_status()
        data = response.json()
        text = data.get("quote")
        author = data.get("author")

        if not text:
            flash("API returned empty quote. Please try again.")
        else:
            saved = save_quote(text, author)
            if not saved:
                flash("This quote already exists in history. Fetching another one might give a new quote.")

    except requests.exceptions.RequestException:
        flash("Could not fetch quote. API is unavailable. Please check your internet and try again. Showing saved history.")
    except Exception as e:
        flash(f"Something went wrong: {e}")

    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
