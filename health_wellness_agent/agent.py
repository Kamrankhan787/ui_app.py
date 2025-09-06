import asyncio
from typing import Dict, Any


class HealthWellnessAgent:
    """Simple agent for handling user goals and updates."""

    async def handle_user(self, goal_text: str, user_ctx: Dict[str, Any]):
        """Generate a plan based on user goal."""
        user_ctx["goal"] = goal_text

        return {
            "goal_analysis": {"goal_summary": f"Analyzing goal: {goal_text}"},
            "meal_plan": [
                {"day": "Day 1", "meals": [{"meal": "Breakfast", "menu": "Oatmeal"}]},
                {"day": "Day 2", "meals": [{"meal": "Lunch", "menu": "Grilled chicken"}]},
            ],
            "workout_plan": {
                "workouts": [
                    {"day": "Monday", "type": "Cardio", "duration_mins": 30},
                    {"day": "Wednesday", "type": "Strength", "duration_mins": 45},
                ]
            },
            "next_checkin": {"date": "2025-09-10", "message": "Check progress"}
        }

    async def accept_update(self, user_ctx: Dict[str, Any], update_data: Dict[str, Any]):
        """Save progress updates."""
        if "progress_logs" not in user_ctx:
            user_ctx["progress_logs"] = []
        user_ctx["progress_logs"].append(update_data)
        return {"status": "success", "logs": user_ctx["progress_logs"]}
