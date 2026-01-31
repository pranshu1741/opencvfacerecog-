from flask import Flask, render_template, Response, request, redirect, url_for, session, flash
from flask_pymongo import PyMongo
from werkzeug.security import generate_password_hash, check_password_hash  # <--- Security
import cv2
import time
import os
from datetime import datetime

from src.camera import ThreadedCamera
from src.detector import FaceDetector
from src.tracker import CentroidTracker
from src.visualizer import Visualizer
from config import settings

app = Flask(__name__)
app.secret_key = settings.SECRET_KEY

# --- MongoDB Setup ---
app.config["MONGO_URI"] = settings.MONGO_URI
mongo = PyMongo(app)

# --- Global Variables ---
camera = None
detector = None
tracker = None
total_unique_faces = set()

# ... [Keep initialize_system and generate_frames functions exactly as they were] ...
def initialize_system():
    global camera, detector, tracker
    if camera is None:
        camera = ThreadedCamera(src=settings.CAMERA_INDEX).start()
        time.sleep(1.0)
    if detector is None:
        detector = FaceDetector()
    if tracker is None:
        tracker = CentroidTracker(maxDisappeared=settings.MAX_DISAPPEARED, maxDistance=settings.MAX_DISTANCE)

def generate_frames():
    # ... [Copy your existing generate_frames code here] ...
    # (I am omitting it to save space, but keep the original code!)
    global total_unique_faces
    initialize_system()
    prev_time = 0
    while True:
        frame = camera.read()
        if frame is None: break
        rects = detector.detect(frame)
        objects = tracker.update(rects)
        for objectID in objects.keys(): total_unique_faces.add(objectID)
        Visualizer.draw_detections(frame, rects)
        Visualizer.draw_tracking(frame, objects)
        curr_time = time.time()
        fps = 1 / (curr_time - prev_time) if prev_time > 0 else 0
        prev_time = curr_time
        Visualizer.draw_hud(frame, fps, len(objects), len(total_unique_faces))
        (flag, encodedImage) = cv2.imencode(".jpg", frame)
        if not flag: continue
        yield(b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + bytearray(encodedImage) + b'\r\n')


# --- ROUTES ---

@app.route('/')
def index():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return render_template('dashboard.html', username=session.get('username'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Check if user already exists
        existing_user = mongo.db.users.find_one({'username': username})
        if existing_user:
            flash('Username already exists!')
            return redirect(url_for('signup'))
        
        # Hash the password and save
        hashed_password = generate_password_hash(password)
        mongo.db.users.insert_one({'username': username, 'password': hashed_password})
        
        flash('Account created! Please log in.')
        return redirect(url_for('login'))
        
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Find user in MongoDB
        user = mongo.db.users.find_one({'username': username})
        
        # Verify password hash
        if user and check_password_hash(user['password'], password):
            session['logged_in'] = True
            session['username'] = username
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password!')
            
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/video_feed')
def video_feed():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/snapshot', methods=['POST'])
def snapshot():
    if camera and camera.frame is not None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"snapshot_{timestamp}.jpg"
        path = os.path.join(settings.SNAPSHOT_DIR, filename)
        cv2.imwrite(path, camera.frame)
        flash(f"Snapshot saved: {filename}")
    return redirect(url_for('index'))

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)
    finally:
        if camera:
            camera.stop()