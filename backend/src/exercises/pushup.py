from typing import Dict, List, Tuple

import mediapipe as mp

from src.core.exercise_base import ExerciseCounter
from src.core.geometry import angle

POSE = mp.solutions.pose.PoseLandmark


class PushUpCounter(ExerciseCounter):
    def update(self, landmarks: List[Tuple[int, int]], visibility: List[float]) -> Dict:
        data = self._points(landmarks, visibility)
        if data is None:
            return {"status": "Get full body in frame"}

        shoulder, elbow, wrist, hip, knee, ankle = data
        elbow_angle = angle(shoulder, elbow, wrist)
        hip_angle = angle(shoulder, hip, knee)

        form_good = hip_angle > 150
        status_text = "Good form" if form_good else "Keep your back straight"

        if elbow_angle <= 80:
            self.stage = "down"
        if elbow_angle >= 160 and self.stage == "down":
            self.stage = "up"
            self.count += 1

        return {
            "line": (shoulder, ankle),
            "color": (0, 255, 0) if form_good else (0, 0, 255),
            "status": status_text,
            "angle": round(elbow_angle, 1),
        }

    def _points(self, landmarks, visibility):
        for side in ("LEFT", "RIGHT"):
            indices = [
                getattr(POSE, f"{side}_SHOULDER").value,
                getattr(POSE, f"{side}_ELBOW").value,
                getattr(POSE, f"{side}_WRIST").value,
                getattr(POSE, f"{side}_HIP").value,
                getattr(POSE, f"{side}_KNEE").value,
                getattr(POSE, f"{side}_ANKLE").value,
            ]
            points = [self._landmark(landmarks, visibility, idx) for idx in indices]
            if all(points):
                return points
        return None
