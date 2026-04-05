from flask import Flask, request, jsonify, send_from_directory
import json, os

app = Flask(__name__, static_folder="static", template_folder="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CUTOFFS_PATH = os.path.join(BASE_DIR, "cutoffs.json")

with open(CUTOFFS_PATH, "r", encoding="utf-8") as f:
    CUTOFFS = json.load(f)

VALID_CATEGORIES = {"OPEN","OBC","SC","ST","EWS","SEBC","TFWS","VJ","NT1","NT2","NT3"}
ALL_BRANCHES = sorted(set(e["branch"] for e in CUTOFFS))

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/branches")
def branches():
    return jsonify(ALL_BRANCHES)

@app.route("/predict")
def predict():
    try:
        percentile = float(request.args.get("percentile", ""))
    except (TypeError, ValueError):
        return jsonify({"error": "Invalid percentile. Enter a number between 0 and 100."}), 400

    if percentile < 0 or percentile > 100:
        return jsonify({"error": "Percentile must be between 0 and 100."}), 400

    branch_input   = request.args.get("branch", "").strip()
    category_input = request.args.get("category", "").strip().upper()

    if not branch_input:
        return jsonify({"error": "Branch is required."}), 400

    if category_input not in VALID_CATEGORIES:
        return jsonify({"error": f"Invalid category. Choose from: {', '.join(sorted(VALID_CATEGORIES))}"}), 400

    branch_lower = branch_input.lower().strip()

    safe_list   = []
    target_list = []
    dream_list  = []
    avoid_list  = []

    for entry in CUTOFFS:
        if entry["branch"].lower().strip() != branch_lower:
            continue
        if entry["category"].upper() != category_input:
            continue
        if entry.get("year") != 2025:
            continue
        try:
            cutoff = float(entry["cutoff"])
        except (TypeError, ValueError):
            continue

        diff  = percentile - cutoff
        if diff < -8:
            continue

        score = round(abs(diff), 4)
        item = {
            "college": entry["college"],
            "branch":  entry["branch"],
            "cutoff":  round(cutoff, 4),
            "score":   score,
            "diff":    round(diff, 4)
        }

        if diff >= 3:
            item["type"] = "SAFE"
            safe_list.append(item)
        elif diff >= -2:
            item["type"] = "TARGET"
            target_list.append(item)
        elif diff >= -6:
            item["type"] = "DREAM"
            dream_list.append(item)
        else:
            item["type"] = "AVOID"
            avoid_list.append(item)

    safe_list.sort(key=lambda x: x["score"])
    target_list.sort(key=lambda x: x["score"])
    dream_list.sort(key=lambda x: x["score"])
    avoid_list.sort(key=lambda x: x["score"])

    safe_list   = safe_list[:10]
    target_list = target_list[:10]
    dream_list  = dream_list[:5]
    avoid_list  = avoid_list[:5]

    best_pool    = sorted(safe_list + target_list, key=lambda x: x["score"])
    best_choices = best_pool[:5]

    total = len(safe_list) + len(target_list) + len(dream_list) + len(avoid_list)

    if total == 0:
        return jsonify({
            "message": "No colleges found. Try different branch or category.",
            "best_choices": [], "safe": [], "target": [], "dream": [], "avoid": []
        })

    return jsonify({
        "message": "Predictions based on CAP Round I 2025 official cutoff data",
        "input": {"percentile": percentile, "branch": branch_input, "category": category_input},
        "best_choices": best_choices,
        "safe":    safe_list,
        "target":  target_list,
        "dream":   dream_list,
        "avoid":   avoid_list
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

