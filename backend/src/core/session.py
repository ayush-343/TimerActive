import time
from typing import Callable

import cv2

from src.core.exercise_base import ExerciseCounter
from src.core.pose_estimator import PoseEstimator


class RealtimeExerciseSession:
    def __init__(self, make_counter: Callable[[], ExerciseCounter], window_title: str):
        self.make_counter = make_counter
        self.window_title = window_title

    def run(self):
        pose = PoseEstimator()
        counter = self.make_counter()
        cap = cv2.VideoCapture(0)
        prev_time = time.time()

        if not cap.isOpened():
            raise RuntimeError(
                "Unable to open webcam. Check if a camera is connected and accessible."
            )

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            pose_result, raw_results = pose.detect(frame)
            overlay = counter.update(pose_result.landmarks, pose_result.visibility)

            frame = pose.draw_default_pose(frame, raw_results)
            self._draw_overlay(frame, overlay)

            cv2.putText(
                frame,
                f"Count: {counter.count}",
                (25, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.0,
                (255, 255, 255),
                2,
            )

            now = time.time()
            fps = int(1 / (now - prev_time + 1e-6))
            prev_time = now
            cv2.putText(frame, f"FPS: {fps}", (25, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)

            cv2.imshow(self.window_title, frame)
            if cv2.waitKey(5) & 0xFF == 27:
                break

        cap.release()
        cv2.destroyAllWindows()
        pose.close()

    def _draw_overlay(self, frame, overlay):
        if not overlay:
            return
        line = overlay.get("line")
        color = overlay.get("color", (255, 255, 255))
        status = overlay.get("status", "")
        angle_value = overlay.get("angle")
        if line:
            cv2.line(frame, line[0], line[1], color, 4)
        cv2.putText(frame, status, (25, frame.shape[0] - 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
        if angle_value is not None:
            cv2.putText(frame, f"Angle: {angle_value}", (25, frame.shape[0] - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
