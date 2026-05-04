class DecisionEngine:
    def __init__(self):
        self.cooldown_seconds = 20
        self.last_comment_timestamp = None

    def should_comment(
        self,
        timestamp_ms,
        subtitle,
        visual_data,
        scene_changed
    ):
        if self.last_comment_timestamp is not None:
            time_since_last_comment = (
                timestamp_ms - self.last_comment_timestamp
            ) / 1000

            if time_since_last_comment < self.cooldown_seconds:
                return {
                    "should_comment": False,
                    "reason": "cooldown",
                    "priority": 0.0
                }

        if scene_changed:
            self.last_comment_timestamp = timestamp_ms

            return {
                "should_comment": True,
                "reason": "scene_change",
                "priority": 0.9
            }

        if subtitle and visual_data["face_count"] >= 2:
            self.last_comment_timestamp = timestamp_ms

            return {
                "should_comment": True,
                "reason": "dialogue_with_multiple_faces",
                "priority": 0.7
            }

        if visual_data["symmetry_score"] > 0.8:
            self.last_comment_timestamp = timestamp_ms

            return {
                "should_comment": True,
                "reason": "strong_symmetry",
                "priority": 0.8
            }

        if visual_data["contrast"] > 40:
            self.last_comment_timestamp = timestamp_ms

            return {
                "should_comment": True,
                "reason": "high_visual_contrast",
                "priority": 0.6
            }

        return {
            "should_comment": False,
            "reason": "not_interesting",
            "priority": 0.0
        }