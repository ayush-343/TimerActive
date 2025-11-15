from typing import Dict, List, Tuple

import mediapipe as mp

from src.core.exercise_base import ExerciseCounter
from src.core.geometry import angle

POSE = mp.solutions.pose.PoseLandmark


class SquatCounter(ExerciseCounter):
    def update(self, landmarks: List[Tuple[int, int]], visibility: List[float]) -> Dict:
        points = self._points(landmarks, visibility)
        if points is None:
            return {"status": "Center yourself in frame"}

        hip, knee, ankle, shoulder = points
        knee_angle = angle(hip, knee, ankle)
        torso_angle = angle(shoulder, hip, knee)

        form_good = 80 <= knee_angle <= 120 and torso_angle > 150
        status_text = "Drive through heels" if not form_good else "Great squat"

        if knee_angle < 90:
            self.stage = "down"
        if knee_angle > 150 and self.stage == "down":
            self.stage = "up"
            self.count += 1

        return {
            "line": (hip, ankle),
            "color": (0, 255, 0) if form_good else (0, 0, 255),
            "status": status_text,
            "angle": round(knee_angle, 1),
        }

    def _points(self, landmarks, visibility):
        for side in ("LEFT", "RIGHT"):
            hip_idx = getattr(POSE, f"{side}_HIP").value
            knee_idx = getattr(POSE, f"{side}_KNEE").value
            ankle_idx = getattr(POSE, f"{side}_ANKLE").value
            shoulder_idx = getattr(POSE, f"{side}_SHOULDER").value
            pts = [
                self._landmark(landmarks, visibility, hip_idx),
                self._landmark(landmarks, visibility, knee_idx),
                self._landmark(landmarks, visibility, ankle_idx),
                self._landmark(landmarks, visibility, shoulder_idx),
            ]
            if all(pts):
                return pts
        return None
