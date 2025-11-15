import math
from typing import Dict, List, Optional, Tuple

import mediapipe as mp

from src.core.exercise_base import ExerciseCounter
from src.core.geometry import angle

POSE = mp.solutions.pose.PoseLandmark


class CurlCounter(ExerciseCounter):
    """Counts dumbbell curls by monitoring elbow flexion."""

    def update(self, landmarks: List[Tuple[int, int]], visibility: List[float]) -> Dict:
        points = self._points(landmarks, visibility)
        if points is None:
            return {"status": "Keep both arms visible"}

        shoulder, elbow, wrist = points
        elbow_angle = angle(shoulder, elbow, wrist)
        upper_arm_len = max(math.dist(shoulder, elbow), 1.0)
        horizontal_offset = abs(shoulder[0] - elbow[0])
        upright_ratio = horizontal_offset / upper_arm_len

        form_good = upright_ratio < 0.35
        status = "Great curl" if form_good else "Keep upper arm still"

        if elbow_angle <= 50:
            self.stage = "up"
        if elbow_angle >= 150 and self.stage == "up":
            self.stage = "down"
            self.count += 1

        return {
            "line": (elbow, wrist),
            "color": (0, 255, 0) if form_good else (0, 0, 255),
            "status": status,
            "angle": round(elbow_angle, 1),
        }

    def _points(
        self, landmarks: List[Tuple[int, int]], visibility: List[float]
    ) -> Optional[Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int]]]:
        for side in ("LEFT", "RIGHT"):
            indices = [
                getattr(POSE, f"{side}_SHOULDER").value,
                getattr(POSE, f"{side}_ELBOW").value,
                getattr(POSE, f"{side}_WRIST").value,
            ]
            pts = [self._landmark(landmarks, visibility, idx) for idx in indices]
            if all(pts):
                return tuple(pts)  # type: ignore[return-value]
        return None
