from flask import Blueprint, render_template, session, redirect, url_for, request
from database.db import DUMMY_STORE, get_db_status

pages_bp = Blueprint("pages", __name__)


def _current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return next((u for u in DUMMY_STORE["users"] if u["id"] == user_id), DUMMY_STORE["users"][0])


def _selected_child(user):
    children = DUMMY_STORE["children"]
    if user:
        user_children = [c for c in children if c["parent_id"] == user["id"]]
        if user_children:
            children = user_children
    child_id = request.args.get("child_id", type=int) or session.get("active_child_id")
    if child_id:
        match = next((c for c in children if c["id"] == child_id), None)
        if match:
            return match, children
    return (children[0] if children else None), children


@pages_bp.route("/")
def home():
    return render_template("index.html", user=_current_user(), active_page="home")


@pages_bp.route("/login")
def login():
    if _current_user():
        return redirect(url_for("pages.dashboard"))
    return render_template("login.html", user=None, active_page="login")


@pages_bp.route("/register")
def register():
    if _current_user():
        return redirect(url_for("pages.dashboard"))
    return render_template("register.html", user=None, active_page="register")


@pages_bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("pages.home"))


@pages_bp.route("/dashboard")
def dashboard():
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    recordings = [r for r in DUMMY_STORE["recordings"] if not active_child or r["child_id"] == active_child["id"]]
    predictions = [p for p in DUMMY_STORE["predictions"] if not active_child or p["child_id"] == active_child["id"]]
    modules = [m for m in DUMMY_STORE["training_modules"] if not active_child or m["child_id"] == active_child["id"]]
    completed_count = sum(1 for m in modules if m["is_completed"])
    latest_prediction = predictions[-1] if predictions else None
    progress_logs = DUMMY_STORE["progress_logs"]

    return render_template(
        "dashboard.html",
        user=user,
        active_page="dashboard",
        active_child=active_child,
        children=children,
        recordings=recordings,
        latest_prediction=latest_prediction,
        modules=modules,
        completed_count=completed_count,
        progress_logs=progress_logs,
        db_status=get_db_status(),
    )


@pages_bp.route("/child-profile")
def child_profile():
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    return render_template(
        "child_profile.html",
        user=user,
        active_page="child_profile",
        active_child=active_child,
        children=children,
    )


@pages_bp.route("/record")
def record_speech():
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    prompts = [
        "Name 5 animals on the picture card",
        "Count from 1 to 10 slowly",
        "Describe what the puppy is doing in the park",
        "Repeat: 'Mama, Dada, Ball, Cup, Water'",
        "Free play conversation (15-30 seconds)",
    ]
    return render_template(
        "record_speech.html",
        user=user,
        active_page="record",
        active_child=active_child,
        children=children,
        prompts=prompts,
        recent_recordings=DUMMY_STORE["recordings"][-4:][::-1],
    )


@pages_bp.route("/prediction")
@pages_bp.route("/prediction/<int:prediction_id>")
def prediction_result(prediction_id=None):
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    predictions = DUMMY_STORE["predictions"]
    if prediction_id:
        prediction = next((p for p in predictions if p["id"] == prediction_id), predictions[-1])
    else:
        prediction = predictions[-1]
    return render_template(
        "prediction_result.html",
        user=user,
        active_page="prediction",
        active_child=active_child,
        children=children,
        prediction=prediction,
        all_predictions=predictions[::-1],
    )


@pages_bp.route("/training")
def training():
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    modules = DUMMY_STORE["training_modules"]
    completed_count = sum(1 for m in modules if m["is_completed"])
    return render_template(
        "training.html",
        user=user,
        active_page="training",
        active_child=active_child,
        children=children,
        modules=modules,
        completed_count=completed_count,
    )


@pages_bp.route("/progress")
def progress():
    user = _current_user() or DUMMY_STORE["users"][0]
    active_child, children = _selected_child(user)
    logs = DUMMY_STORE["progress_logs"]
    return render_template(
        "progress.html",
        user=user,
        active_page="progress",
        active_child=active_child,
        children=children,
        progress_logs=logs,
    )


@pages_bp.route("/about")
def about():
    return render_template("about.html", user=_current_user(), active_page="about")
