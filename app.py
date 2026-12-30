from flask import Flask, render_template, request, redirect, url_for, session, flash
from collections import defaultdict

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"

import json
from visuals import ICONS, TOOLS
from pathlib import Path

# Lessons and quizzes from the PixelGuide learning modules document
MODULES = json.loads(Path(__file__).with_name("modules.json").read_text(encoding="utf-8"))
PASS_MARK = 35  # out of 50 (70%)

# Video lessons: (title, YouTube video ID). TastyTuts beginner course.
VIDEOS = {
    1: [("Photoshop interface", "N24fIAwkchk"), ("Panels and workspaces", "4dT9jpAPz1M")],
    2: [("Making selections", "B25I4ZzJepM")],
    3: [("Transform tools", "6HcaWH766bE")],
    5: [("Type basics", "DKzCW9R1OwM")],
    6: [("Using brushes", "3WBT5kavjqI")],
    7: [("Shape tool", "jPcV0lTw_9o")],
    8: [("Image size and resolution", "ekaCauQFeQw")],
    9: [("Colour in Photoshop", "g-W7BxP6vTg")],
}

ACTIVITY = [
    {"prompt": "You want to move a photo layer to the left side of the canvas. Which tool should you choose?", "choices": ["Move Tool", "Crop Tool", "Type Tool"], "answer": "Move Tool", "explain": "The Move Tool repositions layers and objects."},
    {"prompt": "You want to remove unwanted edges around a photograph. Which tool is most suitable?", "choices": ["Brush Tool", "Crop Tool", "Eyedropper Tool"], "answer": "Crop Tool", "explain": "The Crop Tool trims unwanted outer areas."},
    {"prompt": "You need to sample the exact blue color from an image. Which tool should you use?", "choices": ["Lasso Tool", "Eyedropper Tool", "Move Tool"], "answer": "Eyedropper Tool", "explain": "The Eyedropper Tool samples a color from the image."},
    {"prompt": "You need to add a title to a poster. Which tool should you use?", "choices": ["Type Tool", "Crop Tool", "Hand Tool"], "answer": "Type Tool", "explain": "The Type Tool creates editable text."},
    {"prompt": "You want to select a rectangular area before editing it. Which tool should you use?", "choices": ["Rectangular Marquee Tool", "Brush Tool", "Zoom Tool"], "answer": "Rectangular Marquee Tool", "explain": "The Rectangular Marquee Tool creates rectangular selections."}
]

def get_stats():
    scores = session.get("scores", {})
    completed = session.get("completed", [])
    xp = session.get("xp", 0)
    return scores, completed, xp

@app.route("/")
def home():
    scores, completed, xp = get_stats()
    return render_template("index.html", modules=MODULES, scores=scores,
                           completed=completed, xp=xp, name=session.get("name", "Student"))

@app.route("/start", methods=["POST"])
def start():
    name = request.form.get("name", "").strip()
    if name:
        session["name"] = name[:40]
    return redirect(url_for("home"))

@app.route("/module/<int:module_id>")
def module(module_id):
    item = next((m for m in MODULES if m["id"] == module_id), None)
    if not item:
        return redirect(url_for("home"))
    completed = session.get("completed", [])
    return render_template("module.html", module=item, completed=completed,
                           tools=TOOLS.get(module_id, []), icons=ICONS,
                           my_icons=[p.name for p in Path(app.static_folder, "screenshots", "icons").glob("*.png")],
                           shots=sorted(p.name for p in Path(app.static_folder, "screenshots").glob(f"module{module_id}_*")),
                           videos=VIDEOS.get(module_id, []))

@app.route("/quiz/<int:module_id>", methods=["GET", "POST"])
def quiz(module_id):
    item = next((m for m in MODULES if m["id"] == module_id), None)
    if not item:
        return redirect(url_for("home"))
    result = None
    if request.method == "POST":
        correct = 0
        details = []
        for i, q in enumerate(item["quiz"]):
            chosen = request.form.get(f"q{i}", "")
            is_correct = chosen.isdigit() and int(chosen) == q["answer"]
            correct += int(is_correct)
            details.append({"correct": is_correct, "chosen": chosen, "answer": q["choices"][q["answer"]], })
        xp_before = session.get("xp", 0)
        scores = session.get("scores", {})
        previous = scores.get(str(module_id), 0)
        scores[str(module_id)] = max(previous, correct)
        session["scores"] = scores
        completed = session.get("completed", [])
        if module_id not in completed and correct >= PASS_MARK:
            completed.append(module_id)
            session["completed"] = completed
            session["xp"] = session.get("xp", 0) + 50
        elif correct > previous:
            session["xp"] = session.get("xp", 0) + (correct - previous)
        result = {"correct": correct, "total": len(item["quiz"]), "earned": session.get("xp", 0) - xp_before, "details": details, "passed": correct >= PASS_MARK}
    return render_template("quiz.html", module=item, result=result)

@app.route("/activity", methods=["GET", "POST"])
def activity():
    result = None
    if request.method == "POST":
        correct = 0
        details = []
        for i, q in enumerate(ACTIVITY):
            chosen = request.form.get(f"a{i}", "")
            is_correct = chosen == q["answer"]
            correct += int(is_correct)
            details.append({"correct": is_correct, "chosen": chosen or "No answer", "answer": q["answer"], "explain": q["explain"]})
        best = session.get("activity_best", 0)
        earned = max(0, correct - best) * 5  # XP only for beating your best
        session["activity_best"] = max(best, correct)
        session["xp"] = session.get("xp", 0) + earned
        result = {"correct": correct, "total": len(ACTIVITY), "details": details, "earned": earned}
    return render_template("activity.html", questions=ACTIVITY, result=result,
                           best=session.get("activity_best", 0))

@app.route("/teacher")
def teacher():
    scores, completed, xp = get_stats()
    return render_template("teacher.html", modules=MODULES, scores=scores,
                           completed=completed, xp=xp, name=session.get("name", "Student"))

if __name__ == "__main__":
    app.run(debug=True)
