import cv2
from config import settings

class FaceDetector:
    """
    Wrapper for Face Detection algorithms.
    Currently implements Haar Cascades.
    """
    def __init__(self):
        print(f"[INFO] Loading Haar Cascade from: {settings.CASCADE_PATH}")
        # Load the cascade classifier
        self.detector = cv2.CascadeClassifier(settings.CASCADE_PATH)
        
        if self.detector.empty():
            raise ValueError("Failed to load Cascade XML. Check path in settings.")

    def detect(self, frame):
        """
        Detects faces in the frame.
        """
        # Haar requires grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Perform detection
        rects = self.detector.detectMultiScale(
            gray,
            scaleFactor=settings.SCALE_FACTOR,
            minNeighbors=settings.MIN_NEIGHBORS,
            minSize=settings.MIN_SIZE,
            flags=cv2.CASCADE_SCALE_IMAGE
        )
        
        # Ensure we return a list/array even if empty
        if len(rects) == 0:
            return []
        return rects