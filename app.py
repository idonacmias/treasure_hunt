import json
import os
from flask import Flask, render_template, abort

app = Flask(__name__)

RIDDLES_FILE = os.environ.get("RIDDLES_FILE", "riddles.json")


def load_data():
    """Load riddles from the JSON file."""
    try:
        with open(RIDDLES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        raise RuntimeError(f"Riddles file '{RIDDLES_FILE}' not found.")
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Invalid JSON in riddles file: {e}")


@app.route("/")
def index():
    """Home page — lists all available riddles."""
    riddles = load_data()
    riddle_list = [
        {"key": key, "number": i + 1}
        for i, key in enumerate(riddles.keys())
    ]
    return render_template("index.html", riddles=riddle_list, total=len(riddle_list))

@app.route("/quest/<string:quest_key>")
def quest(quest_key):
    """Individual quest page."""
    quests = load_data()
    if (quest_key not in quests or
       "quest" not in quests[quest_key]):
        abort(404)

    keys = list(quests.keys())
    current_index = keys.index(quest_key) 
    quest_number = current_index + 1
    print(quests[quest_key]["quest"])
    return render_template(
            "quest.html",
            quest_key=quest_key,
            quest_text=quests[quest_key]["quest"],
            number=quest_number,
            total=len(keys),
            next_riddle=quest_number + 1)

@app.route("/riddle/<string:riddle_key>")
def riddle(riddle_key):
    """Individual riddle page."""
    riddles = load_data()

    if riddle_key not in riddles:
        abort(404)

    keys = list(riddles.keys())
    current_index = keys.index(riddle_key)

    print(riddles[riddle_key]["riddle"])
    return render_template(
        "riddle.html",
        riddle_key=riddle_key,
        riddle_text=riddles[riddle_key]["riddle"],
        answer=riddles[riddle_key]["answer"],
        number=current_index + 1,
        total=len(keys),
    )
@app.route("/admin/riddle/<string:riddle_key>")
def riddle_admin(riddle_key):
    """Individual riddle page."""
    riddles = load_data()

    if riddle_key not in riddles:
        abort(404)

    keys = list(riddles.keys())
    current_index = keys.index(riddle_key)

    prev_key = keys[current_index - 1] if current_index > 0 else None
    next_key = keys[current_index + 1] if current_index < len(keys) - 1 else None
    print(riddles[riddle_key]["riddle"])
    return render_template(
        "riddle_admin.html",
        riddle_key=riddle_key,
        riddle_text=riddles[riddle_key]["riddle"],
        answer=riddles[riddle_key]["answer"],
        number=current_index + 1,
        total=len(keys),
        prev_key=prev_key,
        next_key=next_key,
    )

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
