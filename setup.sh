#!/bin/bash
# Setup script for Pi Face Detection
echo " Setting up Pi Face Detection..."

# Update system
echo " Updating system packages..."
sudo apt update && sudo apt upgrade -y

# Install dependencies
echo " Installing dependencies..."
sudo apt install python3-opencv python3-picamera2 cmake -y

# Install Python packages
echo " Installing Python packages..."
pip3 install flask --break-system-packages

# Create models directory
mkdir -p models

# Download face detection models
echo " Downloading AI face detection models..."
wget https://raw.githubusercontent.com/opencv/opencv/master/samples/dnn/face_detector/deploy.prototxt -O models/deploy.prototxt
wget https://github.com/opencv/opencv_3rdparty/raw/dnn_samples_face_detector_20170830/res10_300x300_ssd_iter_140000.caffemodel -O models/face_detector.caffemodel

echo " Setup complete! Run with: python3 face_web.py"
echo " Then open: http://raspberrypi.local:5000"
