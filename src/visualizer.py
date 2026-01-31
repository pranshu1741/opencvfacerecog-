import cv2
from config import settings

class Visualizer:
    @staticmethod
    def draw_hud(frame, fps, count, total_unique):
        # Fix: Added formatting for the HUD info
        info = [
            f"FPS: {fps:.2f}",
            f"Active Faces: {count}",
            f"Total Unique: {total_unique}"
        ]
        
        for i, line in enumerate(info):
            Visualizer.draw_text_with_bg(frame, line, 10, 30 + (i * 25))

    @staticmethod
    def draw_tracking(frame, objects):
        for (objectID, centroid) in objects.items():
            text = f"ID {objectID}"
            # Ensure centroid is a tuple of ints
            c_x, c_y = centroid
            cv2.circle(frame, (c_x, c_y), 4, settings.COLOR_BOX, -1)
            Visualizer.draw_text_with_bg(frame, text, c_x - 10, c_y - 10)

    @staticmethod
    def draw_detections(frame, rects):
        if rects is not None:
            for (x, y, w, h) in rects:
                cv2.rectangle(frame, (x, y), (x + w, y + h), settings.COLOR_BOX, 2)

    @staticmethod
    def draw_text_with_bg(frame, text, x, y):
        (w, h), baseline = cv2.getTextSize(
            text, settings.FONT, settings.FONT_SCALE, settings.THICKNESS
        )
        cv2.rectangle(frame, (x, y - h - 5), (x + w, y + 5), settings.COLOR_BG_TEXT, cv2.FILLED)
        cv2.putText(frame, text, (x, y), settings.FONT, settings.FONT_SCALE, settings.COLOR_TEXT, settings.THICKNESS)