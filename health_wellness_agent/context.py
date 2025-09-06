class UserSessionContext:
    """Stores session-level user data."""

    def __init__(self, name="Guest", uid=1, diet_preferences=None, experience_level="beginner"):
        self.data = {
            "name": name,
            "uid": uid,
            "diet_preferences": diet_preferences,
            "experience_level": experience_level,
            "goal": None,
            "meal_plan": None,
            "workout_plan": None,
            "progress_logs": [],
        }

    def to_dict(self):
        return self.data