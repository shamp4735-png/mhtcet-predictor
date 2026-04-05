# MHT CET 2025 College Predictor
## Data: Official CAP Round I Cutoffs — 7,000+ records, 314 colleges, 2025-26

---

## Files in this project

```
mhtcet_app/
├── app.py             ← Flask backend (all filtering logic here)
├── cutoffs.json       ← 7,027 real cutoff records from official PDF
├── requirements.txt   ← Python dependencies
├── README.md          ← This file
└── static/
    └── index.html     ← Frontend (HTML + CSS + JS)
```

---

## Run on Replit

1. Go to https://replit.com → New Repl → **Python** template
2. Upload all files (keep folder structure):
   - `app.py` in root
   - `cutoffs.json` in root
   - `static/index.html` inside a `static/` folder
3. In Replit Shell, run:
   ```
   pip install flask
   ```
4. Click **Run** (or in Shell: `python app.py`)
5. Your site opens in the Replit browser preview
6. To share: click **Deploy** → Replit gives you a public URL

---

## Run Locally (on your laptop)

```bash
# Install Flask
pip install flask

# Run
python app.py
```
Then open: http://localhost:5000

---

## Run on Any Free Hosting (Render.com — Recommended)

1. Push files to GitHub
2. Go to https://render.com → New → Web Service
3. Connect your GitHub repo
4. Build command: `pip install flask`
5. Start command: `python app.py`
6. Free plan gives you a public URL — share on WhatsApp!

---

## How It Works

**Backend (app.py):**
- Loads cutoffs.json on startup
- `/predict?percentile=87.45&branch=Computer Engineering&category=OPEN`
- Filters only matching branch + category + year=2025
- Ignores entries where: `percentile < cutoff - 8`
- Classifies:
  - SAFE:   percentile >= cutoff + 3
  - TARGET: cutoff-2 <= percentile < cutoff+3
  - DREAM:  cutoff-6 <= percentile < cutoff-2
  - AVOID:  cutoff-8 <= percentile < cutoff-6
- Scores: abs(percentile - cutoff) — lower = better match
- Returns top 5 Best Choices + Safe(10) + Target(10) + Dream(5) + Avoid(5)

**Frontend (index.html):**
- Fetches branch list dynamically from `/branches`
- Calls `/predict` API and renders results
- Print to PDF button built in

---

## Categories Supported
OPEN, OBC, SC, ST, EWS, SEBC, TFWS, VJ, NT1, NT2, NT3

## Data Source
Maharashtra State CET Cell — Official CAP Round I Cutoff List 2025-26
