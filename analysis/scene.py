import cv2
import numpy as np

class SceneDetector:
    def __init__(self, threshold=25.0):
        self.previous_frame = None
        self.threshold = threshold

    def detect_scene_change(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        if self.previous_frame is None:
            self.previous_frame = gray
            return False, 0.0

        diff = cv2.absdiff(self.previous_frame, gray)

        score = np.mean(diff)

        self.previous_frame = gray

        is_scene_change = score > self.threshold

        return is_scene_change, float(score)

    def reset(self):
        self.previous_frame = None