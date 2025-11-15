import cv2
import mediapipe as mp
from dataclasses import dataclass
from typing import List, Tuple


@dataclass
class PoseResult:
    landmarks: List[Tuple[int, int]]
    visibility: List[float]


class PoseEstimator:
    """Light wrapper around MediaPipe Pose to keep the rest of the app clean."""

    def __init__(self, detection_confidence: float = 0.5, tracking_confidence: float = 0.5):
        self._pose = mp.solutions.pose.Pose(
            static_image_mode=False,
            model_complexity=1,
            enable_segmentation=False,
            min_detection_confidence=detection_confidence,
            min_tracking_confidence=tracking_confidence,
        )
        self._landmark_drawing = mp.solutions.drawing_utils
        self._connections = mp.solutions.pose.POSE_CONNECTIONS

    def detect(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb.flags.writeable = False
        results = self._pose.process(rgb)
        rgb.flags.writeable = True
        landmarks, visibility = [], []
        if results.pose_landmarks:
            for lm in results.pose_landmarks.landmark:
                h, w = frame.shape[:2]
                landmarks.append((int(lm.x * w), int(lm.y * h)))
                visibility.append(lm.visibility)
        return PoseResult(landmarks=landmarks, visibility=visibility), results

    def draw_default_pose(self, frame, results):
        if results is None or not results.pose_landmarks:
            return frame
        self._landmark_drawing.draw_landmarks(frame, results.pose_landmarks, self._connections)
        return frame

    def close(self):
        self._pose.close()
