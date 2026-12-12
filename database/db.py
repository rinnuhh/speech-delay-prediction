"""Database helper supporting MySQL with an automatic in-memory dummy fallback."""

from datetime import datetime
from werkzeug.security import generate_password_hash
from config import Config

try:
    import mysql.connector
    from mysql.connector import Error as MySQLError
except ImportError:
    mysql = None
    MySQLError = Exception


def get_mysql_connection():
    """Return an active MySQL connection, or None if unavailable."""
    if mysql is None:
        return None
    try:
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            port=Config.MYSQL_PORT,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE,
            connection_timeout=2,
        )
        return conn
    except MySQLError:
        return None


# In-memory dummy store used when MySQL is not running locally
DUMMY_STORE = {
    "users": [
        {
            "id": 1,
            "full_name": "Sarah Jenkins",
            "email": "parent@demo.com",
            "password_hash": generate_password_hash("demo1234"),
            "phone": "+1 (555) 234-8910",
            "role": "parent",
            "created_at": "2026-10-01 09:00:00",
        }
    ],
    "children": [
        {
            "id": 1,
            "parent_id": 1,
            "full_name": "Leo Jenkins",
            "date_of_birth": "2023-08-15",
            "age_months": 39,
            "gender": "male",
            "primary_language": "English",
            "known_conditions": "Mild recurrent ear infections (resolved)",
            "notes": "Very expressive with gestures; enjoys animal picture books and singing.",
        },
        {
            "id": 2,
            "parent_id": 1,
            "full_name": "Maya Jenkins",
            "date_of_birth": "2024-11-10",
            "age_months": 25,
            "gender": "female",
            "primary_language": "English",
            "known_conditions": "None reported",
            "notes": "Uses 2-word phrases consistently; curious about colors and shapes.",
        },
    ],
    "recordings": [
        {
            "id": 1,
            "child_id": 1,
            "file_name": "leo_animal_naming.wav",
            "file_path": "/static/uploads/leo_animal_naming.wav",
            "duration_seconds": 18,
            "prompt_used": "Name 5 animals on the picture card",
            "source_type": "microphone",
            "recorded_at": "2026-11-20 10:15:00",
        },
        {
            "id": 2,
            "child_id": 1,
            "file_name": "leo_story_retell.mp3",
            "file_path": "/static/uploads/leo_story_retell.mp3",
            "duration_seconds": 24,
            "prompt_used": "Describe what the puppy is doing",
            "source_type": "upload",
            "recorded_at": "2026-11-24 14:40:00",
        },
    ],
    "predictions": [
        {
            "id": 1,
            "recording_id": 1,
            "child_id": 1,
            "child_name": "Leo Jenkins",
            "age_months": 39,
            "risk_level": "Moderate Risk",
            "risk_score": 54,
            "confidence_pct": 86,
            "phoneme_clarity_score": 62,
            "vocabulary_diversity_score": 58,
            "fluency_rhythm_score": 71,
            "summary": (
                "Placeholder screening indicates mild consonant cluster simplification "
                "and slightly reduced two-to-three word phrase frequency for 39 months."
            ),
            "recommendation": (
                "Begin daily 10-minute interactive sound imitation and picture-naming games. "
                "Schedule a follow-up screening in 4 weeks or consult a pediatric SLP for baseline evaluation."
            ),
            "created_at": "2026-11-24 14:42:00",
        }
    ],
    "training_modules": [
        {
            "id": 1,
            "child_id": 1,
            "title": "Animal Sound Echoes",
            "category": "Phoneme Articulation",
            "target_age_group": "24-48 months",
            "duration_minutes": 10,
            "difficulty": "Beginner",
            "description": "Playful imitation of /m/, /b/, /p/, and /d/ sounds using friendly farm animal cards.",
            "steps": [
                "Show the cow, sheep, and duck cards one at a time.",
                "Model the sound slowly while keeping eye contact.",
                "Celebrate every vocal attempt with a sticker or high-five.",
            ],
            "is_completed": True,
        },
        {
            "id": 2,
            "child_id": 1,
            "title": "Two-Word Action Builders",
            "category": "Expressive Vocabulary",
            "target_age_group": "24-42 months",
            "duration_minutes": 12,
            "difficulty": "Beginner",
            "description": "Combine familiar nouns with simple action verbs like 'puppy jump' and 'ball roll'.",
            "steps": [
                "Pick 3 favorite toys and place them in a basket.",
                "Demonstrate an action and say the two-word phrase clearly.",
                "Pause 5 seconds to give your child space to imitate.",
            ],
            "is_completed": False,
        },
        {
            "id": 3,
            "child_id": 1,
            "title": "Bubble Breath & Rhythm",
            "category": "Oral Motor & Fluency",
            "target_age_group": "18-48 months",
            "duration_minutes": 8,
            "difficulty": "Beginner",
            "description": "Gentle breath-control and syllable pacing games synchronized with popping bubbles.",
            "steps": [
                "Blow slow bubbles and say 'pop, pop, pop' on each burst.",
                "Encourage rounded-lip blowing before speaking.",
                "Repeat for 5 playful rounds.",
            ],
            "is_completed": False,
        },
        {
            "id": 4,
            "child_id": 1,
            "title": "Storybook Question Time",
            "category": "Receptive & Turn-Taking",
            "target_age_group": "30-48 months",
            "duration_minutes": 15,
            "difficulty": "Intermediate",
            "description": "Guided 'who' and 'what' prompts during shared picture-book reading.",
            "steps": [
                "Point to a character and ask 'Who is sleeping?'",
                "Wait patiently and expand your child's answer by one word.",
                "Keep the tone warm, relaxed, and conversational.",
            ],
            "is_completed": False,
        },
    ],
    "progress_logs": [
        {"id": 1, "child_id": 1, "week_label": "Week 1", "clarity_score": 52, "vocabulary_words": 68, "sessions_completed": 3, "logged_at": "2026-10-20"},
        {"id": 2, "child_id": 1, "week_label": "Week 2", "clarity_score": 56, "vocabulary_words": 79, "sessions_completed": 4, "logged_at": "2026-10-27"},
        {"id": 3, "child_id": 1, "week_label": "Week 3", "clarity_score": 60, "vocabulary_words": 92, "sessions_completed": 5, "logged_at": "2026-11-03"},
        {"id": 4, "child_id": 1, "week_label": "Week 4", "clarity_score": 65, "vocabulary_words": 108, "sessions_completed": 5, "logged_at": "2026-11-10"},
        {"id": 5, "child_id": 1, "week_label": "Week 5", "clarity_score": 69, "vocabulary_words": 124, "sessions_completed": 6, "logged_at": "2026-11-17"},
        {"id": 6, "child_id": 1, "week_label": "Week 6", "clarity_score": 74, "vocabulary_words": 141, "sessions_completed": 6, "logged_at": "2026-11-24"},
    ],
}


def now_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_db_status():
    """Return whether MySQL is connected or dummy fallback is active."""
    conn = get_mysql_connection()
    if conn is not None:
        conn.close()
        return {"mode": "mysql", "connected": True}
    return {"mode": "dummy_fallback", "connected": False}
