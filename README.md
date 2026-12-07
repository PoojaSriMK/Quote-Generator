# Quote Generator with History

A Flask web app that fetches random quotes from a public API, saves them in a SQLite database, and shows the last 10 quotes. History survives restarts.

## Features
- Fetch random quote from https://dummyjson.com/quotes/random
- Save quote in SQLite database (quotes.db)
- Show latest quote + last 10 quotes history
- No duplicate quotes are saved (UNIQUE constraint)
- Friendly error message if API fails
- History persists after restart

## Tech Used
- Python, Flask
- SQLite3
- Requests
- HTML / CSS

## Project Structure
Quote-Generator/
├── app.py
├── requirements.txt
├── templates/
│   └── index.html
└── quotes.db (created automatically on run)

## Setup & Run Steps
1. Clone the repo:
   git clone https://github.com/PoojaSriMK/Quote-Generator.git
   cd Quote-Generator

2. Install dependencies:
   pip install -r requirements.txt

3. Run the app:
   python app.py

4. Open in browser:
   http://127.0.0.1:5000

5. Click "Get New Quote" to fetch and save a new quote.

## How It Works
- `/` - Shows latest quote and last 10 quotes from DB
- `/new` - Fetches from API, saves if not duplicate, redirects to home
- If API fails, shows error message and keeps showing saved history
- Duplicate quotes are ignored using SQLite UNIQUE constraint


## Screenshot

<img width="1913" height="921" alt="Screenshot 2026-12-07 132322" src="https://github.com/user-attachments/assets/8bf86a87-87ed-4f2e-ab7e-be434e39768c" />

