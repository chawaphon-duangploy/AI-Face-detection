from flask import Flask, Response, jsonify
from picamera2 import Picamera2
import cv2
import numpy as np
import time
import threading

app = Flask(__name__)

# Load AI face detection model
net = cv2.dnn.readNetFromCaffe('models/deploy.prototxt', 'models/face_detector.caffemodel')

# Camera setup
picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(main={"format": "RGB888", "size": (640, 480)}))
picam2.start()
time.sleep(2)

# Shared state
latest_frame = None
face_count = 0
fps = 0
lock = threading.Lock()

def detection_thread():
    global latest_frame, face_count, fps
    frame_count = 0
    fps_time = time.time()
    faces = []

    while True:
        frame = picam2.capture_array()
        frame_count += 1

        # Calculate FPS every 10 frames
        if frame_count % 10 == 0:
            fps = round(10 / (time.time() - fps_time), 1)
            fps_time = time.time()

        # Run face detection every 2 frames for performance
        if frame_count % 2 == 0:
            small = cv2.resize(frame, (300, 300))
            blob = cv2.dnn.blobFromImage(small, 1.0, (300, 300), (104.0, 177.0, 123.0))
            net.setInput(blob)
            detections = net.forward()
            faces = []
            h, w = frame.shape[:2]
            for i in range(detections.shape[2]):
                confidence = detections[0, 0, i, 2]
                if confidence > 0.5:
                    box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
                    faces.append((box.astype("int"), round(float(confidence) * 100, 1)))

        face_count = len(faces)

        # Draw bounding boxes
        display = frame.copy()
        for (x1, y1, x2, y2), conf in faces:
            cv2.rectangle(display, (x1, y1), (x2, y2), (0, 255, 0), 2)
            label = f'Face {conf}%'
            cv2.rectangle(display, (x1, y1-25), (x1+len(label)*11, y1), (0, 255, 0), -1)
            cv2.putText(display, label, (x1+2, y1-7), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 0, 0), 2)

        # Draw FPS and face count overlay
        cv2.rectangle(display, (0, 0), (200, 60), (0, 0, 0), -1)
        cv2.putText(display, f'FPS: {fps}', (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.putText(display, f'Faces: {face_count}', (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        # Encode frame as JPEG
        _, buffer = cv2.imencode('.jpg', display, [cv2.IMWRITE_JPEG_QUALITY, 75])
        with lock:
            latest_frame = buffer.tobytes()

# Start detection in background thread
t = threading.Thread(target=detection_thread, daemon=True)
t.start()

def generate_frames():
    while True:
        with lock:
            if latest_frame is None:
                continue
            frame = latest_frame
        yield (b'--frame\r\nContent-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        time.sleep(0.03)

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Pi Face Detection</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { background: #0a0a0a; color: #00ff00; font-family: monospace; min-height: 100vh; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 20px; }
            h1 { font-size: 1.8em; margin-bottom: 15px; text-shadow: 0 0 10px #00ff00; letter-spacing: 2px; }
            .container { border: 2px solid #00ff00; border-radius: 8px; overflow: hidden; box-shadow: 0 0 30px rgba(0,255,0,0.3); }
            img { display: block; width: 100%; max-width: 640px; }
            .footer { margin-top: 12px; font-size: 0.85em; color: #007700; }
        </style>
    </head>
    <body>
        <h1> Pi Face Detection</h1>
        <div class="container">
            <img src="/video">
        </div>
        <div class="footer">Powered by Raspberry Pi 4 + Camera Module 3</div>
    </body>
    </html>
    '''

@app.route('/video')
def video():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/stats')
def stats():
    return jsonify({"faces": face_count, "fps": fps})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, threaded=True)
