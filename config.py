import os
import cv2

class Settings:
    # ... [Keep your existing Camera/Face Detection/Tracking settings here] ...
    CAMERA_INDEX = 0
    FRAME_WIDTH = 640
    FRAME_HEIGHT = 480
    CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    SCALE_FACTOR = 1.1
    MIN_NEIGHBORS = 5
    MIN_SIZE = (30, 30)
    MAX_DISAPPEARED = 40
    MAX_DISTANCE = 50
    COLOR_BOX = (0, 255, 0)
    COLOR_TEXT = (255, 255, 255)
    COLOR_BG_TEXT = (0, 0, 0)
    FONT = cv2.FONT_HERSHEY_SIMPLEX
    FONT_SCALE = 0.5
    THICKNESS = 1
    SNAPSHOT_DIR = "static/snapshots"

    # --- WEB & DATABASE SETTINGS ---
    SECRET_KEY = "hg001"
    
    # IMPORTANT:
    # 1. I added '/facecount_db' before the '?' (This fixes the NoneType error)
    # 2. REPLACE 'YOUR_REAL_PASSWORD_HERE' with your actual password!
    MONGO_URI = "mongodb+srv://hg001:hg001@logincluster0.nbcpl21.mongodb.net/facecount_db?appName=LoginCluster0"

settings = Settings()

if not os.path.exists(settings.SNAPSHOT_DIR):
    try:
        os.makedirs(settings.SNAPSHOT_DIR)
    except OSError:
        pass