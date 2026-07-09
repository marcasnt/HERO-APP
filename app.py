"""
Backend H.E.R.O. - seguimiento del plan Gold IFBB Fitness Challenge
API REST + persistencia local en JSON
"""
import json
import os
from datetime import datetime
from flask import Flask, jsonify, request, send_from_directory

from plan_data import PLAN, STATIONS, STATION_GOALS, BLOCKS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "hero_data.json")

app = Flask(__name__, static_folder="static")


def _load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"sessions": {}, "tests": {}, "scores": []}


def _save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def _key(week, day):
    return f"w{week}_{day}"


# ===== Rutas API =====

@app.route("/api/plan")
def get_plan():
    """Devuelve el plan completo con bloques"""
    plan = {}
    for w, data in PLAN.items():
        plan[str(w)] = {
            "week": w,
            "block": data["block"],
            "week_label": data["week_label"],
            "days": data["days"],
        }
    return jsonify({"plan": plan, "blocks": BLOCKS, "stations": STATIONS})


@app.route("/api/week/<int:week>")
def get_week(week):
    if week not in PLAN:
        return jsonify({"error": "Semana no encontrada"}), 404
    return jsonify({
        "week": week,
        "block": PLAN[week]["block"],
        "week_label": PLAN[week]["week_label"],
        "days": PLAN[week]["days"],
    })


@app.route("/api/session/<int:week>/<int:day>")
def get_session(week, day):
    if week not in PLAN:
        return jsonify({"error": "Semana no encontrada"}), 404
    days = PLAN[week]["days"]
    if day < 1 or day > len(days):
        return jsonify({"error": "Día no encontrado"}), 404
    d = days[day - 1]
    data = _load_data()
    key = _key(week, day)
    saved = data["sessions"].get(key, {})
    return jsonify({
        "week": week,
        "day": day,
        "day_name": d["day"],
        "focus": d["focus"],
        "warmup": d["warmup"],
        "exercises": d["exercises"],
        "saved": saved,
    })


@app.route("/api/save", methods=["POST"])
def save_session():
    body = request.get_json()
    week = body["week"]
    day = body["day"]
    completed = body.get("completed", {})  # {exercise_index: true/false}
    reps_log = body.get("reps_log", {})   # {exercise_index: {"target": "5", "actual": "5", "notes": "..."}}
    data = _load_data()
    key = _key(week, day)
    data["sessions"][key] = {
        "completed": completed,
        "reps_log": reps_log,
        "date": datetime.now().isoformat(),
    }
    _save_data(data)
    return jsonify({"ok": True})


@app.route("/api/station_tests", methods=["GET", "POST"])
def station_tests():
    data = _load_data()
    if request.method == "POST":
        body = request.get_json()
        station = body["station"]
        week = body.get("week")
        reps_valid = body.get("reps_valid", 0)
        reps_invalid = body.get("reps_invalid", 0)
        rpe = body.get("rpe", 5)
        shoulder = body.get("shoulder", 0)
        notes = body.get("notes", "")
        entry = {
            "station": station,
            "week": week,
            "reps_valid": reps_valid,
            "reps_invalid": reps_invalid,
            "rpe": rpe,
            "shoulder": shoulder,
            "notes": notes,
            "date": datetime.now().isoformat(),
        }
        data["tests"].setdefault(station, []).append(entry)
        # Calcular HERO Score del test
        hero_score = reps_valid - reps_invalid
        entry["hero_score"] = hero_score
        _save_data(data)
        return jsonify({"ok": True, "entry": entry})
    return jsonify({"tests": data["tests"], "stations": STATIONS, "goals": STATION_GOALS})


@app.route("/api/progress")
def progress():
    data = _load_data()
    sessions = data["sessions"]
    total_sessions = 80
    completed_sessions = sum(1 for v in sessions.values() if any(v.get("completed", {}).values()))
    completed_exercises = 0
    total_exercises = 416
    for v in sessions.values():
        completed_exercises += sum(1 for x in v.get("completed", {}).values() if x)

    # Progreso por estación (mejor marca)
    station_best = {}
    for st, entries in data["tests"].items():
        if entries:
            best = max(entries, key=lambda e: e.get("hero_score", 0))
            station_best[st] = {
                "best_reps": best["reps_valid"],
                "best_score": best.get("hero_score", best["reps_valid"] - best["reps_invalid"]),
                "latest": entries[-1],
                "history": entries,
            }
    return jsonify({
        "sessions_done": completed_sessions,
        "sessions_total": total_sessions,
        "exercises_done": completed_exercises,
        "exercises_total": total_exercises,
        "station_best": station_best,
    })


@app.route("/api/hero_score")
def hero_score():
    data = _load_data()
    # Último test de cada estación
    latest = {}
    for st, entries in data["tests"].items():
        if entries:
            latest[st] = entries[-1]
    total_valid = sum(e.get("reps_valid", 0) for e in latest.values())
    total_invalid = sum(e.get("reps_invalid", 0) for e in latest.values())
    score = total_valid - total_invalid
    return jsonify({
        "total_valid": total_valid,
        "total_invalid": total_invalid,
        "score": score,
        "per_station": latest,
    })


# ===== Servir estático =====
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/<path:path>")
def static_proxy(path):
    return send_from_directory("static", path)


if __name__ == "__main__":
    print("=== H.E.R.O. App iniciada en http://localhost:5000 ===")
    app.run(debug=True, port=5000)
