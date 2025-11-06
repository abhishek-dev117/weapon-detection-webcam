"""
app.py - Flask web app for real-time weapon detection using YOLOv8 and webcam
"""
from flask import Flask, render_template, Response, jsonify, request, redirect, url_for, flash, session
import cv2
from ultralytics import YOLO
import threading
import numpy as np
import winsound  # For beep sound on Windows
from functools import wraps
from config import SECRET_KEY, ADMIN_CREDENTIALS

app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY

# Load YOLOv8 model
model = YOLO('yolov8n.pt')
WEAPON_CLASSES = ['knife', 'scissors', 'gun']
weapon_detected_flag = False
lock = threading.Lock()

# Video capture
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam.")

# Video streaming generator

def gen_frames():
    global weapon_detected_flag
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        results = model(frame)
        weapon_found = False
        for result in results:
            boxes = result.boxes
            for box in boxes:
                cls_id = int(box.cls[0])
                conf = float(box.conf[0])
                label = model.names[cls_id]
                if label in WEAPON_CLASSES and conf > 0.4:
                    weapon_found = True
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0,0,255), 2)
                    cv2.putText(frame, f'{label} {conf:.2f}', (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
        with lock:
            weapon_detected_flag = weapon_found
        if weapon_found:
            cv2.putText(frame, 'WEAPON DETECTED!', (20,40), cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,0,255), 3)
            print("Weapon detected!")
            # Make a beep sound (frequency=1000Hz, duration=500ms)
            winsound.Beep(1000, 500)
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        print(f"Login attempt for username: {username}")  # Debug log
        
        if username in ADMIN_CREDENTIALS:
            if ADMIN_CREDENTIALS[username] == password:
                session['username'] = username
                session.permanent = True
                print(f"Login successful for {username}")  # Debug log
                return redirect(url_for('index'))
            else:
                print(f"Invalid password for {username}")  # Debug log
                flash('Invalid password', 'error')
        else:
            print(f"Username {username} not found")  # Debug log
            flash('Username not found', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    return render_template('index.html', username=session.get('username'))

@app.route('/video_feed')
@login_required
def video_feed():
    """Video streaming route."""
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/weapon_status')
@login_required
def weapon_status():
    """Return weapon detection status as JSON."""
    with lock:
        status = weapon_detected_flag
    return jsonify({'weapon_detected': status})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
