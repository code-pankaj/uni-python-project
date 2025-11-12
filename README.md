# Basic Unit Convertor (Flask + HTML/CSS)

This small project is a simple unit converter built with Python (Flask) serving an HTML/CSS frontend. It supports length, weight, and temperature conversions.

Getting started

1. Create a virtual environment and install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the app:

```bash
python app.py
```

3. Open http://127.0.0.1:5000 in your browser.

Files
- `app.py` – Flask app and conversion logic
- `templates/index.html` – frontend UI
- `static/styles.css` – simple styling
- `requirements.txt` – Python deps

Notes
- This is intentionally small and easy to extend. Add more categories/units in `app.py`'s `UNITS` and conversion helpers.
