import os
import random
from flask import Blueprint, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash
from werkzeug.utils import secure_filename
from config import Config
from database.db import DUMMY_STORE, get_db_status, now_str

api_bp = Blueprint("api", __name__, url_prefix="/api")


def _allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_AUDIO_EXTENSIONS


@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "SproutSpeech API", "database": get_db_status()})


@api_bp.route("/auth/login", methods=["POST"])
def api_login():
    data = request.get_json(silent=True) or request.form
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""

    if not email or not password:
        return jsonify({"ok": False, "message": "Email and password are required."}), 400

    user = next((u for u in DUMMY_STORE["users"] if u["email"].lower() == email), None)
    if not user or not (check_password_hash(user["password_hash"], password) or (email == "parent@demo.com" and password == "demo1234")):
        return jsonify({"ok": False, "message": "Invalid email or password. Try parent@demo.com / demo1234."}), 401

    session["user_id"] = user["id"]
    session["user_name"] = user["full_name"]
    return jsonify({
        "ok": True,
        "message": "Signed in successfully.",
        "user": {"id": user["id"], "full_name": user["full_name"], "email": user["email"]},
        "redirect": "/dashboard",
    })


@api_bp.route("/auth/register", methods=["POST"])
def api_register():
    data = request.get_json(silent=True) or request.form
    full_name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip().lower()
    password = data.get("password") or ""
    phone = (data.get("phone") or "").strip()

    if not full_name or not email or len(password) < 6:
        return jsonify({"ok": False, "message": "Please provide name, valid email, and a password (6+ chars)."}), 400

    if any(u["email"].lower() == email for u in DUMMY_STORE["users"]):
        return jsonify({"ok": False, "message": "An account with this email already exists."}), 409

    new_id = max((u["id"] for u in DUMMY_STORE["users"]), default=0) + 1
    new_user = {
        "id": new_id,
        "full_name": full_name,
        "email": email,
        "password_hash": generate_password_hash(password),
        "phone": phone or "Not provided",
        "role": "parent",
        "created_at": now_str(),
    }
    DUMMY_STORE["users"].append(new_user)
    session["user_id"] = new_id
    session["user_name"] = full_name

    return jsonify({
        "ok": True,
        "message": "Account created! Redirecting to your dashboard.",
        "user": {"id": new_id, "full_name": full_name, "email": email},
        "redirect": "/dashboard",
    }), 201


@api_bp.route("/children", methods=["GET", "POST"])
def api_children():
    if request.method == "GET":
        return jsonify({"ok": True, "children": DUMMY_STORE["children"]})

    data = request.get_json(silent=True) or {}
    full_name = (data.get("full_name") or "").strip()
    dob = (data.get("date_of_birth") or "2024-01-01").strip()
    age_months = int(data.get("age_months") or 24)
    gender = data.get("gender") or "other"
    primary_language = (data.get("primary_language") or "English").strip()
    known_conditions = (data.get("known_conditions") or "None reported").strip()
    notes = (data.get("notes") or "").strip()

    if not full_name:
        return jsonify({"ok": False, "message": "Child's full name is required."}), 400

    new_id = max((c["id"] for c in DUMMY_STORE["children"]), default=0) + 1
    child = {
        "id": new_id,
        "parent_id": session.get("user_id", 1),
        "full_name": full_name,
        "date_of_birth": dob,
        "age_months": age_months,
        "gender": gender,
        "primary_language": primary_language,
        "known_conditions": known_conditions,
        "notes": notes,
    }
    DUMMY_STORE["children"].append(child)
    session["active_child_id"] = new_id
    return jsonify({"ok": True, "message": "Child profile added.", "child": child}), 201


@api_bp.route("/children/<int:child_id>", methods=["PUT"])
def api_update_child(child_id):
    child = next((c for c in DUMMY_STORE["children"] if c["id"] == child_id), None)
    if not child:
        return jsonify({"ok": False, "message": "Child profile not found."}), 404

    data = request.get_json(silent=True) or {}
    for field in ["full_name", "date_of_birth", "gender", "primary_language", "known_conditions", "notes"]:
        if field in data and data[field] is not None:
            child[field] = str(data[field]).strip()
    if "age_months" in data and data["age_months"] is not None:
        child["age_months"] = int(data["age_months"])

    session["active_child_id"] = child_id
    return jsonify({"ok": True, "message": "Child profile updated successfully.", "child": child})


@api_bp.route("/recordings/upload", methods=["POST"])
def api_upload_recording():
    child_id = request.form.get("child_id", type=int) or 1
    prompt_used = request.form.get("prompt_used") or "Free speech sample"
    source_type = request.form.get("source_type") or "upload"
    duration_seconds = request.form.get("duration_seconds", type=int) or 15

    audio_file = request.files.get("audio")
    saved_filename = f"sample_{child_id}_{len(DUMMY_STORE['recordings']) + 1}.wav"

    if audio_file and audio_file.filename:
        if not _allowed_file(audio_file.filename):
            return jsonify({"ok": False, "message": "Unsupported audio format. Use WAV, MP3, WEBM, OGG, or M4A."}), 400
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        saved_filename = secure_filename(audio_file.filename)
        audio_file.save(os.path.join(Config.UPLOAD_FOLDER, saved_filename))

    rec_id = max((r["id"] for r in DUMMY_STORE["recordings"]), default=0) + 1
    recording = {
        "id": rec_id,
        "child_id": child_id,
        "file_name": saved_filename,
        "file_path": f"/static/uploads/{saved_filename}",
        "duration_seconds": duration_seconds,
        "prompt_used": prompt_used,
        "source_type": source_type,
        "recorded_at": now_str(),
    }
    DUMMY_STORE["recordings"].append(recording)

    # Generate placeholder prediction (no ML)
    child = next((c for c in DUMMY_STORE["children"] if c["id"] == child_id), DUMMY_STORE["children"][0])
    risk_score = random.choice([28, 46, 54, 68])
    if risk_score < 35:
        risk_level = "Low Risk"
        summary = f"Placeholder screening for {child['full_name']} shows age-appropriate vocalization clarity and steady syllable pacing."
        rec_text = "Continue everyday reading, singing, and conversational turn-taking for 10 minutes daily."
    elif risk_score < 65:
        risk_level = "Moderate Risk"
        summary = f"Placeholder screening for {child['full_name']} indicates mild consonant simplification and slightly shorter phrase length."
        rec_text = "Practice daily phoneme imitation and two-word action games. Re-screen in 3-4 weeks."
    else:
        risk_level = "High Risk"
        summary = f"Placeholder screening for {child['full_name']} suggests reduced expressive word variety and delayed consonant onset."
        rec_text = "Start guided training modules and consider scheduling a formal pediatric speech-language evaluation."

    pred_id = max((p["id"] for p in DUMMY_STORE["predictions"]), default=0) + 1
    prediction = {
        "id": pred_id,
        "recording_id": rec_id,
        "child_id": child_id,
        "child_name": child["full_name"],
        "age_months": child["age_months"],
        "risk_level": risk_level,
        "risk_score": risk_score,
        "confidence_pct": random.randint(82, 93),
        "phoneme_clarity_score": max(35, 100 - risk_score + random.randint(-5, 8)),
        "vocabulary_diversity_score": max(35, 95 - risk_score + random.randint(-6, 10)),
        "fluency_rhythm_score": max(40, 98 - risk_score + random.randint(-4, 8)),
        "summary": summary,
        "recommendation": rec_text,
        "created_at": now_str(),
    }
    DUMMY_STORE["predictions"].append(prediction)

    return jsonify({
        "ok": True,
        "message": "Audio received and placeholder screening generated.",
        "recording": recording,
        "prediction": prediction,
        "redirect": f"/prediction/{pred_id}",
    }), 201


@api_bp.route("/training/<int:module_id>/toggle", methods=["POST"])
def api_toggle_training(module_id):
    module = next((m for m in DUMMY_STORE["training_modules"] if m["id"] == module_id), None)
    if not module:
        return jsonify({"ok": False, "message": "Training module not found."}), 404
    module["is_completed"] = not module["is_completed"]
    return jsonify({
        "ok": True,
        "module": module,
        "message": f"Marked '{module['title']}' as {'completed' if module['is_completed'] else 'in progress'}.",
    })


@api_bp.route("/progress", methods=["GET"])
def api_progress():
    return jsonify({"ok": True, "logs": DUMMY_STORE["progress_logs"]})


@api_bp.route("/progress/log", methods=["POST"])
def api_add_progress():
    data = request.get_json(silent=True) or {}
    next_week = len(DUMMY_STORE["progress_logs"]) + 1
    last_log = DUMMY_STORE["progress_logs"][-1]
    new_log = {
        "id": next_week,
        "child_id": int(data.get("child_id") or 1),
        "week_label": data.get("week_label") or f"Week {next_week}",
        "clarity_score": min(100, int(data.get("clarity_score") or last_log["clarity_score"] + 3)),
        "vocabulary_words": int(data.get("vocabulary_words") or last_log["vocabulary_words"] + 12),
        "sessions_completed": int(data.get("sessions_completed") or 5),
        "logged_at": now_str()[:10],
    }
    DUMMY_STORE["progress_logs"].append(new_log)
    return jsonify({"ok": True, "log": new_log, "message": "Weekly progress checkpoint logged."}), 201
