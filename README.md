<<<<<<< HEAD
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
=======
# AI-Based Early Speech Delay Prediction and Training in Children

## Overview

This project is a Final Year B.Tech Computer Science and Engineering project that aims to develop an AI-powered web application for the early screening of speech delay in children.

The system analyzes children's speech using speech processing, natural language processing, and machine learning techniques to predict possible speech delay, recommend personalized training exercises, and monitor the child's progress over time.

> **Note:** This system is designed as a screening and support tool only. It does not replace professional clinical diagnosis.

---

## Features

- User authentication
- Child profile management
- Speech recording and upload
- Audio preprocessing
- Speech-to-Text conversion
- Natural Language Processing
- Speech delay risk prediction
- Personalized training recommendations
- Progress dashboard
- Report generation

---

## Technology Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask

### Audio Processing
- Librosa

### Speech-to-Text
- Whisper

### Natural Language Processing
- spaCy

### Machine Learning
- Random Forest (Scikit-learn)
- XGBoost

### Database
- MySQL

### Version Control
- Git
- GitHub

### IDE
- Visual Studio Code

---

## Project Structure

```
SpeechDelayPrediction/
│
├── frontend/
├── backend/
├── ml/
├── database/
├── datasets/
├── documentation/
├── README.md
└── requirements.txt
```

---

## Team Members

- Rinsha V.
- Fairoosa Jahaan
- Nilfa K.T.

---

## Project Status

🚧 Phase II – Development Started

Current Progress:
- Repository created
- Project structure initialized
- Technology stack finalized
- Development in progress

---

## Future Work

- Implement speech preprocessing pipeline
- Train and evaluate machine learning models
- Integrate speech-to-text and NLP modules
- Develop personalized training module
- Deploy the application to the cloud
>>>>>>> 13bd77531d5829aa58f2a1311e38d2da48a1f1f4
