# 🎩 The Riddle Box — Flask App

A Flask app that serves riddles from a JSON file, one per page, with a reveal-the-answer button.

## Project Structure

```
riddle_app/
├── app.py               # Flask application
├── riddles.json         # Your riddles data file
├── gunicorn.conf.py     # Production server config
├── requirements.txt
└── templates/
    ├── base.html        # Shared layout
    ├── index.html       # Riddle list page
    ├── riddle.html      # Single riddle page (reused for all riddles)
    └── 404.html         # Error page
```

## Riddles JSON Format

```json
{
  "unique_key": {
    "riddle": "Your riddle question here?",
    "answer": "The answer"
  },
  "another_key": {
    "riddle": "Another question?",
    "answer": "Another answer"
  }
}
```

The `unique_key` becomes part of the URL: `/riddle/unique_key`

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt
```

## Running

### Development
```bash
python app.py
# App runs at http://localhost:5000
```

### Production (Gunicorn)
```bash
gunicorn -c gunicorn.conf.py app:app
# App runs at http://0.0.0.0:8000
```

### Custom riddles file path
```bash
RIDDLES_FILE=/path/to/my_riddles.json gunicorn -c gunicorn.conf.py app:app
```

## Routes

| Route | Description |
|---|---|
| `/` | Lists all riddles |
| `/riddle/<key>` | Individual riddle page with reveal button |
