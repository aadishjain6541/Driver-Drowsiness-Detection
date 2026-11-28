# Driver Drowsiness Detection System

A Python computer-vision project that monitors a driver's eyes through a webcam. If the eyes remain closed for a set number of frames, the program displays a warning and plays an alarm.

## Why I made this project

Driver fatigue can be dangerous, especially during long journeys. This project is a learning prototype that demonstrates how a camera and computer vision can be used to notice prolonged eye closure and alert the user.

## Features

- Detects a face and tracks eye landmarks using MediaPipe.
- Calculates Eye Aspect Ratio (EAR) to estimate whether the eyes are open or closed.
- Checks eye closure over multiple frames to reduce instant false alarms.
- Displays driver status on the live camera window.
- Plays an alarm when prolonged eye closure is detected.
- Stops the alarm when the eyes open again.

## Technologies

- Python
- OpenCV
- MediaPipe
- NumPy
- Pygame

## Project structure

```text
driver-drowsiness-detection/
├── main.py
├── requirements.txt
└── README.md
```

## Installation

Use Python 3.10 or 3.11 in a virtual environment for best compatibility with the MediaPipe package.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/driver-drowsiness-detection.git
cd driver-drowsiness-detection
```

### 2. Create and activate a virtual environment

Windows:

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

macOS / Linux:

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the project

```bash
python main.py
```

Allow camera access if your operating system asks for permission. Press `q` in the camera window to close the program.

## How it works

1. OpenCV reads frames from the webcam.
2. MediaPipe Face Mesh finds facial landmarks, including points around both eyes.
3. The program calculates the Eye Aspect Ratio (EAR). A lower EAR can indicate that the eyes are closed.
4. If EAR stays below the configured threshold for enough consecutive frames, the program triggers a warning and alarm.
5. When the eyes open again, the frame counter resets and the alarm stops.

## Settings you can adjust

Open `main.py` and change these values:

```python
EAR_THRESHOLD = 0.21
CLOSED_FRAMES_LIMIT = 18
CAMERA_INDEX = 0
```

Different cameras, lighting conditions, and users can produce different EAR values. These settings may need testing and calibration.

## Limitations and safety

- This is an educational prototype, not a certified driver-monitoring or vehicle safety system.
- It can make mistakes because of lighting, camera position, glasses, face movement, or individual eye shape.
- It does not reliably detect every kind of fatigue or microsleep.
- Do not use this project as a substitute for rest, safe driving practices, or a commercial vehicle safety system.
- Test it while parked in a safe place. Do not operate or adjust a laptop while driving.

## Future improvements

- Add a dashboard with drowsiness statistics.
- Save warning events with timestamps.
- Add a setup screen to calibrate the EAR threshold.
- Test with different lighting and camera positions.
- Explore additional fatigue signals, while clearly measuring false alarms and missed detections.

## Author

**Your Name**

A Python project built for learning computer vision and practical problem-solving.
