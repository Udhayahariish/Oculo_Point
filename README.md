# 👁️ OculoPoint: Real-Time Eye-Gaze Virtual Mouse

OculoPoint is an AI-powered virtual mouse system that enables users to control the mouse cursor using eye movements and perform mouse clicks through eye blinks. Built with **Python**, **OpenCV**, **MediaPipe Face Mesh**, **PyAutoGUI**, and **NumPy**, this project demonstrates the practical application of Computer Vision and Human-Computer Interaction (HCI) for hands-free computer interaction.

---

## 📌 Features

- 👁️ Real-time eye tracking using a webcam
- 🖱️ Cursor control through eye movement
- 👆 Left mouse click using left eye blink
- 👉 Right mouse click using right eye blink
- 🎯 Smooth cursor movement with motion filtering
- ⚡ Low-latency real-time performance
- 💻 Cross-platform compatibility
- 📷 Works with a standard webcam
- 🧠 AI-powered facial landmark detection using MediaPipe Face Mesh
- ♿ Hands-free computer interaction

---

## 🛠️ Technologies Used

- Python 3.x
- OpenCV
- MediaPipe Face Mesh
- PyAutoGUI
- NumPy

---

## ⚙️ How It Works

The application captures live video from the webcam and processes each frame using MediaPipe Face Mesh to detect facial landmarks.

### Workflow

1. Capture live webcam video.
2. Detect facial landmarks.
3. Locate the iris position.
4. Map iris coordinates to screen coordinates.
5. Move the mouse cursor.
6. Detect eye blinks.
7. Trigger left or right mouse clicks.
8. Apply cursor smoothing for stable movement.

---

## 📂 Project Structure

```bash
OculoPoint/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── screenshots/
│   └── .gitkeep
│
├── docs/
│   └── PROJECT_OVERVIEW.md
│
└── assets/
    └── .gitkeep
```

---

## 💻 Requirements

- Python 3.9 or later
- Webcam
- Windows / Linux / macOS
- Good lighting conditions

---

---

## 🎯 Applications

- Human-Computer Interaction (HCI)
- Accessibility Solutions
- Touch-Free Computing
- AI & Computer Vision Research
- Smart Workstations
- Educational Projects
- Healthcare Assistive Technology

---

## 🚀 Future Enhancements

- Double-click detection
- Scroll using eye gestures
- Drag-and-drop support
- Eye calibration system
- Custom sensitivity settings
- Multi-monitor support
- Voice command integration
- Machine Learning-based blink detection
- Performance optimization using GPU acceleration

---

---

## 🐞 Known Limitations

- Performance depends on lighting conditions.
- Requires a visible face for accurate tracking.
- Accuracy may decrease with rapid head movements.
- Webcam quality affects tracking precision.

---

## 📈 Learning Outcomes

This project helped in understanding:

- Computer Vision
- Face Landmark Detection
- Eye Tracking
- Human-Computer Interaction
- AI-based Gesture Recognition
- Python Automation
- Real-Time Video Processing

---

## 👨‍💻 Author

**Udhaya Hariish K S**

🔗 GitHub: https://github.com/Udhayahariish


---

## 💬 Feedback

If you have suggestions, encounter issues, or would like to contribute improvements, feel free to:

- Open an Issue
- Submit a Pull Request
- Share your feedback through GitHub Discussions

Your feedback is highly appreciated and helps improve the project.

---

## ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future development.

---

## 📜 License

This project is licensed under the **MIT License**.

