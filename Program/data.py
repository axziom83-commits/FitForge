# ============================================================================
#  data.py
#  Handles saving and loading user data to/from the local computer as JSON.
#  Data is stored in ~/Documents/FitnessApp/ on both Windows and macOS.
#  This is the foundation for progress tracking and achievements later.
# ============================================================================

import json
import os
from pathlib import Path
from datetime import datetime
from profile import UserProfile


# ── Where data lives on the user's computer ───────────────────────────────────

def get_app_data_dir() -> Path:
    """Returns the FitnessApp folder inside the user's Documents directory."""
    documents = Path.home() / "Documents"
    app_dir   = documents / "FitnessApp"
    app_dir.mkdir(parents=True, exist_ok=True)
    return app_dir


# ── Convert UserProfile ↔ dict ────────────────────────────────────────────────

def profile_to_dict(user: UserProfile) -> dict:
    return {
        "age":                          user.age,
        "gender":                       user.gender,
        "motivation":                   user.motivation,
        "goal":                         user.goal,
        "body_goal":                    user.body_goal,
        "current_build":                user.current_build,
        "fitness_experience":           user.fitness_experience,
        "previous_best_shape":          user.previous_best_shape,
        "familiarity_with_working_out": user.familiarity_with_working_out,
        "previous_fails":               user.previous_fails,
        "target_zones":                 user.target_zones,
        "times_per_week":               user.times_per_week,
        "time_per_workout":             user.time_per_workout,
        "diet":                         user.diet,
        "unit_system":                  user.unit_system,
        "activity_level":               user.activity_level,
        "height":                       user.height,
        "weight":                       user.weight,
        "weight_goal":                  user.weight_goal,
    }


def dict_to_profile(data: dict) -> UserProfile:
    user = UserProfile()
    user.age                          = data.get("age", "")
    user.gender                       = data.get("gender", "")
    user.motivation                   = data.get("motivation", "")
    user.goal                         = data.get("goal", "")
    user.body_goal                    = data.get("body_goal", "")
    user.current_build                = data.get("current_build", "")
    user.fitness_experience           = data.get("fitness_experience", "")
    user.previous_best_shape          = data.get("previous_best_shape", "")
    user.familiarity_with_working_out = data.get("familiarity_with_working_out", "")
    user.previous_fails               = data.get("previous_fails", "")
    user.target_zones                 = data.get("target_zones", "")
    user.times_per_week               = data.get("times_per_week", "")
    user.time_per_workout             = data.get("time_per_workout", "")
    user.diet                         = data.get("diet", "")
    user.unit_system                  = data.get("unit_system", "metric")
    user.activity_level               = data.get("activity_level", "")
    user.height                       = data.get("height", 0.0)
    user.weight                       = data.get("weight", 0.0)
    user.weight_goal                  = data.get("weight_goal", 0.0)
    return user


# ── Save / Load profile ───────────────────────────────────────────────────────

def save_profile(user: UserProfile):
    """Saves the user's profile to profile.json in the FitnessApp folder."""
    path = get_app_data_dir() / "profile.json"
    with open(path, "w") as f:
        json.dump(profile_to_dict(user), f, indent=4)


def load_profile() -> UserProfile | None:
    """Loads the user's profile if it exists. Returns None if not found."""
    path = get_app_data_dir() / "profile.json"
    if not path.exists():
        return None
    with open(path, "r") as f:
        data = json.load(f)
    return dict_to_profile(data)


# ── Save generated plan as txt ────────────────────────────────────────────────

def save_plan_txt(content: str):
    """
    Saves the generated plan as a timestamped .txt file.
    e.g. FitnessApp/plans/plan_2025-03-07.txt
    """
    plans_dir = get_app_data_dir() / "plans"
    plans_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    path      = plans_dir / f"plan_{timestamp}.txt"

    with open(path, "w") as f:
        f.write(content)

    return path   # return the path so the UI can tell the user where it saved


# ── Streak tracking ──────────────────────────────────────────────────────────

def load_streak() -> dict:
    """
    Loads streak data. Returns a dict with:
      - current_streak: int
      - last_logged:    date string (YYYY-MM-DD) or ""
      - longest_streak: int
    """
    path     = get_app_data_dir() / "streak.json"
    defaults = {"current_streak": 0, "last_logged": "", "longest_streak": 0}
    if not path.exists():
        return defaults
    with open(path, "r") as f:
        return json.load(f)


def log_workout_today() -> dict:
    """
    Marks today as a workout day and updates the streak.
    Returns the updated streak dict.
    """
    from datetime import date, timedelta

    path   = get_app_data_dir() / "streak.json"
    streak = load_streak()
    today  = date.today().isoformat()

    if streak["last_logged"] == today:
        # Already logged today — no change
        return streak

    yesterday = (date.today() - timedelta(days=1)).isoformat()

    if streak["last_logged"] == yesterday:
        streak["current_streak"] += 1
    else:
        # Streak broken or first ever log
        streak["current_streak"] = 1

    streak["last_logged"]    = today
    streak["longest_streak"] = max(streak["longest_streak"], streak["current_streak"])

    with open(path, "w") as f:
        json.dump(streak, f, indent=4)

    return streak


# ── Progress tracking ────────────────────────────────────────────────────────

def load_progress() -> dict:
    """
    Loads all progress data. Returns a dict with:
      - weight_log:    [ { "date": "YYYY-MM-DD", "weight": float }, ... ]
      - workout_log:   [ { "date": "YYYY-MM-DD", "split": str, "day": str,
                           "exercises": [ { "name": str, "sets": int, "reps": int } ] }, ... ]
    """
    path     = get_app_data_dir() / "progress.json"
    defaults = {"weight_log": [], "workout_log": []}
    if not path.exists():
        return defaults
    with open(path, "r") as f:
        return json.load(f)


def save_progress(progress: dict):
    """Saves progress data back to progress.json."""
    path = get_app_data_dir() / "progress.json"
    with open(path, "w") as f:
        json.dump(progress, f, indent=4)


def log_weight(weight: float):
    """Adds a weight entry for today. Overwrites if already logged today."""
    from datetime import date
    progress = load_progress()
    today    = date.today().isoformat()

    # Remove existing entry for today if present
    progress["weight_log"] = [e for e in progress["weight_log"] if e["date"] != today]
    progress["weight_log"].append({"date": today, "weight": weight})

    # Keep sorted by date
    progress["weight_log"].sort(key=lambda e: e["date"])
    save_progress(progress)


def log_workout_session(split: str, day: str, exercises: list):
    """
    Logs a full workout session.
    exercises = [ { "name": str, "sets": int, "reps": int }, ... ]
    """
    from datetime import date
    progress = load_progress()
    progress["workout_log"].append({
        "date":      date.today().isoformat(),
        "split":     split,
        "day":       day,
        "exercises": exercises
    })
    save_progress(progress)


# ── App settings (theme preference etc.) ─────────────────────────────────────

def save_settings(settings: dict):
    """Saves app settings (e.g. theme) to settings.json."""
    path = get_app_data_dir() / "settings.json"
    with open(path, "w") as f:
        json.dump(settings, f, indent=4)


def load_settings() -> dict:
    """Loads app settings. Returns defaults if file doesn't exist."""
    path = get_app_data_dir() / "settings.json"
    defaults = {"theme": "dark"}
    if not path.exists():
        return defaults
    with open(path, "r") as f:
        return json.load(f)