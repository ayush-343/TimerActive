from abc import ABC, abstractmethod
from typing import Dict, List, Tuple


class ExerciseCounter(ABC):
    """Common utilities for converting pose landmarks to counts."""

    def __init__(self, min_visibility: float = 0.7):
        self.count = 0
        self.stage = "start"
        self.min_visibility = min_visibility

    @abstractmethod
    def update(self, landmarks: List[Tuple[int, int]], visibility: List[float]) -> Dict:
        """Return overlay metadata with keys: left_point, right_point, color, text."""

    def _landmark(self, landmarks, visibility, index):
        if index >= len(landmarks) or index >= len(visibility):
            return None
        if visibility[index] < self.min_visibility:
            return None
        return landmarks[index]
