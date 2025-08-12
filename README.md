# FingerVolumeControl

Control your system volume by measuring the distance between your thumb and index finger using real-time hand tracking with OpenCV and MediaPipe—gesture-based, hands-free volume adjustment.

## Features
- Real-time hand detection and tracking using MediaPipe
- Volume control based on thumb-index finger gap distance
- Smooth and intuitive gesture-based volume adjustment
- Works with any standard webcam
- Easy to set up and use

## Tech Stack
- Python
- OpenCV
- MediaPipe

## How It Works
The program captures video input from your webcam and detects hand landmarks. It calculates the distance between your thumb and index finger and maps this distance to system volume levels, allowing you to increase or decrease the volume with simple finger gestures.

## Installation
1. Clone the repository:
    ```bash
    git clone https://github.com/<your-username>/<repo-name>.git
    cd <repo-name>
    ```

2. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage
Run the main script:
```bash
python volume_control.py

License
MIT License
