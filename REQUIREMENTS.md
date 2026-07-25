# Requirements

# OculoPoint: Real-Time Eye-Gaze Virtual Mouse

This document describes the hardware, software, and Python package requirements necessary to run the OculoPoint application successfully.

---

# System Requirements

The following minimum and recommended system specifications are suggested for optimal performance.

| Component | Minimum Requirement | Recommended Requirement |
|-----------|---------------------|--------------------------|
| Operating System | Windows 10 / Ubuntu 20.04 / macOS 11 | Windows 11 / Ubuntu 22.04 / macOS 13 |
| Processor | Intel Core i3 (2nd Gen) | Intel Core i5 / AMD Ryzen 5 or higher |
| RAM | 4 GB | 8 GB or higher |
| Storage | 500 MB Free Space | 2 GB Free Space |
| Webcam | 720p USB or Built-in Webcam | 1080p HD Webcam |
| Python | Python 3.9 | Python 3.10 or later |
| Internet | Required for installation only | Stable Internet |

---

# Software Requirements

The project requires the following software components.

- Python 3.9 or above
- Visual Studio Code (Recommended)
- Git
- GitHub Account (Optional)
- Webcam Driver
- Command Prompt / PowerShell / Terminal

---

# Python Libraries

Install the required Python packages using the following command:

```bash
pip install -r requirements.txt
```

Or install each package manually:

```bash
pip install opencv-python
pip install mediapipe
pip install pyautogui
pip install numpy
```

---

# requirements.txt

Create a file named **requirements.txt** with the following content:

```text
opencv-python
mediapipe
pyautogui
numpy
```

---

# Library Description

## OpenCV

OpenCV is an open-source computer vision library used to capture webcam video, process image frames, and display real-time video.

Purpose:
- Webcam access
- Image processing
- Video frame capture
- Image display

---

## MediaPipe Face Mesh

MediaPipe Face Mesh detects facial landmarks, including eye and iris positions.

Purpose:
- Face detection
- Facial landmark detection
- Iris tracking
- Eye tracking

---

## PyAutoGUI

PyAutoGUI controls the operating system's mouse cursor.

Purpose:
- Move mouse cursor
- Left mouse click
- Right mouse click
- Screen resolution detection

---

## NumPy

NumPy performs numerical and mathematical computations.

Purpose:
- Coordinate calculations
- Array operations
- Data processing
- Cursor smoothing calculations

---

# Hardware Requirements

The following hardware components are required.

## Webcam

A webcam is required for capturing the user's face.

Recommended Resolution

- 1280 × 720 (HD)
- 1920 × 1080 (Full HD)

---

## Processor

Recommended CPUs:

- Intel Core i5
- Intel Core i7
- AMD Ryzen 5
- AMD Ryzen 7

The application also runs on Intel Core i3 processors with reduced performance.

---

## Memory

Minimum RAM

4 GB

Recommended RAM

8 GB or above

---

## Display

Any monitor resolution is supported.

Examples:

- 1366 × 768
- 1600 × 900
- 1920 × 1080
- 2560 × 1440

---

# Supported Operating Systems

The project has been designed to run on multiple platforms.

✔ Windows 10

✔ Windows 11

✔ Ubuntu Linux

✔ macOS

---

# Development Environment

The project was developed using:

Programming Language

Python

IDE

Visual Studio Code

Version Control

Git

Repository Hosting

GitHub

---

# Installation Steps

## Step 1

Clone the repository.

```bash
git clone https://github.com/YourUsername/OculoPoint.git
```

---

## Step 2

Navigate into the project folder.

```bash
cd OculoPoint
```

---

## Step 3

(Optional) Create a virtual environment.

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Step 4

Install project dependencies.

```bash
pip install -r requirements.txt
```

---

## Step 5

Run the application.

```bash
python main.py
```

---

# Camera Permissions

Ensure that camera permissions are enabled.

Windows

Settings → Privacy & Security → Camera → Allow desktop apps to access your camera.

macOS

System Settings → Privacy & Security → Camera → Enable terminal or IDE access.

Linux

Verify webcam access using:

```bash
ls /dev/video*
```

---

# Performance Recommendations

For the best experience:

- Use a well-lit environment.
- Keep your face centered in the webcam frame.
- Maintain a distance of 50–70 cm from the webcam.
- Use an HD webcam for better eye detection.
- Close unnecessary background applications.
- Ensure stable lighting without strong reflections.

---

# Common Installation Issues

### Python Not Found

Ensure Python is installed and added to the system PATH.

Check version:

```bash
python --version
```

---

### Webcam Not Detected

Verify webcam functionality using the default Camera application.

---

### ModuleNotFoundError

Install missing packages:

```bash
pip install -r requirements.txt
```

---

### Permission Denied

Run the terminal or IDE with appropriate permissions if camera or mouse access is blocked.

---

# Tested Configuration

The project has been successfully tested with the following configuration.

Operating System:
Windows 11

Python Version:
3.10

IDE:
Visual Studio Code

Camera:
Integrated HD Webcam

Libraries:
- OpenCV
- MediaPipe
- NumPy
- PyAutoGUI

---

# Summary

OculoPoint requires only a standard webcam, Python, and a few open-source libraries to provide an AI-powered eye-gaze virtual mouse system. The lightweight architecture ensures easy installation, cross-platform compatibility, and smooth real-time performance, making it suitable for educational, research, and accessibility applications.
