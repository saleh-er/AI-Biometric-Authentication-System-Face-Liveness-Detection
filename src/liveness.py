import cv2
import numpy as np
from scipy.spatial import distance as dist

# IMPORTATION "FORCEE" : On contourne le bug .solutions
try:
    import mediapipe.python.solutions.face_mesh as mp_face_mesh
except:
    import mediapipe as mp
    mp_face_mesh = mp.python.solutions.face_mesh

class LivenessDetector:
    def __init__(self):
        # Initialisation directe
        self.face_mesh = mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5
        )
        
        # Les points de repère pour le calcul EAR
        self.LEFT_EYE = [362, 385, 387, 263, 373, 380]
        self.RIGHT_EYE = [33, 160, 158, 133, 153, 144]
        self.EAR_THRESHOLD = 0.18

    def get_ear(self, landmarks, eye_indices):
        points = []
        for i in eye_indices:
            p = landmarks[i]
            points.append((p.x, p.y))
        v1 = dist.euclidean(points[1], points[5])
        v2 = dist.euclidean(points[2], points[4])
        h = dist.euclidean(points[0], points[3])
        return (v1 + v2) / (2.0 * h)

    def check_liveness(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        if results.multi_face_landmarks:
            landmarks = results.multi_face_landmarks[0].landmark
            left_ear = self.get_ear(landmarks, self.LEFT_EYE)
            right_ear = self.get_ear(landmarks, self.RIGHT_EYE)
            avg_ear = (left_ear + right_ear) / 2.0
            return avg_ear < self.EAR_THRESHOLD, avg_ear
        return False, 0