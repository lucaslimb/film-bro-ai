import cv2
import numpy as np


class VisionManager:
    def __init__(self, video_path: str):
        self.cap = cv2.VideoCapture(video_path)

        self.face_detector = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

    def get_frame_at(self, timestamp_ms: int):
        self.cap.set(cv2.CAP_PROP_POS_MSEC, timestamp_ms)

        success, frame = self.cap.read()

        if not success:
            return None

        return frame

    def analyze_frame(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))

        saturation = float(np.mean(hsv[:, :, 1]))

        dominant_color = self.get_dominant_color(frame)

        edge_density = self.get_edge_density(gray)

        symmetry_score = self.get_symmetry_score(gray)

        motion_energy = self.get_motion_energy(gray)

        face_count = self.detect_faces(gray)

        visual_temperature = self.get_visual_temperature(frame)

        return {
            "brightness": brightness,
            "contrast": contrast,
            "saturation": saturation,
            "dominant_color": dominant_color,
            "edge_density": edge_density,
            "symmetry_score": symmetry_score,
            "motion_energy": motion_energy,
            "face_count": face_count,
            "visual_temperature": visual_temperature
        }

    def get_dominant_color(self, frame):
        pixels = frame.reshape((-1, 3))
        mean_color = np.mean(pixels, axis=0)

        return {
            "b": round(float(mean_color[0]), 2),
            "g": round(float(mean_color[1]), 2),
            "r": round(float(mean_color[2]), 2)
        }

    def get_edge_density(self, gray):
        edges = cv2.Canny(gray, 100, 200)

        edge_pixels = np.sum(edges > 0)
        total_pixels = edges.size

        return float(edge_pixels / total_pixels)

    def get_symmetry_score(self, gray):
        height, width = gray.shape

        left = gray[:, :width // 2]
        right = gray[:, width // 2:]

        right_flipped = cv2.flip(right, 1)

        min_width = min(left.shape[1], right_flipped.shape[1])

        left = left[:, :min_width]
        right_flipped = right_flipped[:, :min_width]

        diff = np.mean(np.abs(left.astype(float) - right_flipped.astype(float)))

        return float(1 / (1 + diff))

    def get_motion_energy(self, gray):
        blurred = cv2.GaussianBlur(gray, (9, 9), 0)

        variance = cv2.Laplacian(blurred, cv2.CV_64F).var()

        return float(variance)

    def detect_faces(self, gray):
        faces = self.face_detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=4
        )

        return len(faces)

    def get_visual_temperature(self, frame):
        blue_channel = np.mean(frame[:, :, 0])
        red_channel = np.mean(frame[:, :, 2])

        if red_channel > blue_channel:
            return "warm"

        return "cold"