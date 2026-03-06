#  Raspberry Pi AI Face Detection

A real-time AI face detection web dashboard built with Raspberry Pi 4 and Camera Module 3.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green)
![Flask](https://img.shields.io/badge/Flask-2.x-red)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-4-red)

---

##  Features

-  Real-time face detection via browser
-  Live FPS counter
-  Confidence percentage per face
-  Green bounding boxes around detected faces
-  Works on mobile & desktop browser
-  `/stats` API endpoint for face count & FPS
-  Optimized with threading for smooth video

---

## ️ Hardware Requirements

| Component | Details |
|---|---|
| Raspberry Pi | Pi 4 Model B (2GB+ RAM recommended) |
| Camera | Camera Module 3 (or any Pi camera) |
| Storage | 16GB+ microSD card |
| OS | Raspberry Pi OS (Bookworm or later) |

---

##  Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/pi-face-detection.git
cd pi-face-detection
```

### 2. Run Setup Script
```bash
chmod +x setup.sh
./setup.sh
```

### 3. Run the App
```bash
python3 face_web.py
```

### 4. Open in Browser
```
http://raspberrypi.local:5000
```

---

##  Manual Installation

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install dependencies
sudo apt install python3-opencv python3-picamera2 cmake -y

# Install Python packages
pip3 install flask --break-system-packages

# Download AI models
mkdir models
wget https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt -O models/deploy.prototxt
wget https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel -O models/face_detector.caffemodel
```

---

##  Project Structure

```
pi-face-detection/
├── face_web.py          # Main application
├── setup.sh             # Auto setup script
├── requirements.txt     # Python dependencies
├── models/              # AI model files (downloaded by setup.sh)
│   ├── deploy.prototxt
│   └── face_detector.caffemodel
└── README.md
```

---

##  API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Web dashboard with live camera feed |
| `/video` | Raw MJPEG video stream |
| `/stats` | JSON with face count and FPS |

### Example `/stats` response:
```json
{
  "faces": 2,
  "fps": 15.3
}
```

---

##  Performance

| Setting | FPS |
|---|---|
| 640x480 + face detection | ~10-15 fps |
| 320x240 + face detection | ~20-25 fps |

---

##  How It Works

```
 Camera captures frame
        ↓
 OpenCV DNN processes frame
        ↓
 SSD face detection model runs
        ↓
 Draws boxes around detected faces
        ↓
 Streams to browser via Flask
```

The app uses **OpenCV's Deep Neural Network (DNN)** module with a pre-trained **SSD (Single Shot Detector)** model trained on face data.

---

##  Troubleshooting

| Problem | Fix |
|---|---|
| `No cameras available` | Check ribbon cable connection |
| Slow FPS | Reduce resolution to 320x240 |
| Blue face color | Check color space conversion |
| Can't connect to browser | Make sure Pi and Mac are on same Wi-Fi |

---

##  License

MIT License — feel free to use and modify!

---

##  Author

Built with ️ on Raspberry Pi 4
```bash
ssh your_username@raspberrypi.local
```
