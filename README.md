# SproutSpeech — AI-Based Early Speech Delay Prediction & Training System

A clean, medical, and child-friendly web application prototype for early childhood speech delay screening, parent tracking, and personalized home training.

> **Note:** This version uses **dummy data and placeholder APIs** with no machine learning model implemented yet.

## Tech Stack

- **Frontend:** HTML5, CSS3 (Green & White responsive theme), Vanilla JavaScript
- **Backend:** Python Flask
- **Database:** MySQL (`database/schema.sql` & `database/seed.sql`) with automatic in-memory dummy fallback when MySQL is not running locally

## Folder Structure

```text
SpeechDelayPrediction/
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── README.md
├── database/
│   ├── db.py
│   ├── schema.sql
│   └── seed.sql
├── routes/
│   ├── __init__.py
│   ├── pages.py
│   └── api.py
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── charts.css
│   ├── js/
│   │   ├── main.js
│   │   ├── recorder.js
│   │   └── charts.js
│   └── uploads/
└── templates/
    ├── base.html
    ├── components/
    │   ├── navbar.html
    │   ├── footer.html
    │   └── stat_card.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── child_profile.html
    ├── record_speech.html
    ├── prediction_result.html
    ├── training.html
    ├── progress.html
    └── about.html
```

## Setup & Run

1. **Create & activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

2. **Configure MySQL (optional for initial demo)**
   - Import `database/schema.sql` and `database/seed.sql` into MySQL.
   - Copy `.env.example` to `.env` and update `MYSQL_USER`, `MYSQL_PASSWORD`, and `MYSQL_DATABASE`.
   - If MySQL is not running, the app automatically uses the built-in dummy store.

3. **Run the Flask app**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your browser.

4. **Demo Login**
   - **Email:** `parent@demo.com`
   - **Password:** `demo1234`
