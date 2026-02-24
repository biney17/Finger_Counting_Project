# ✋ Finger Counting Project – Hand Gesture Recognition

## 📌 Project Overview

Finger Counting Project is a **Computer Vision project** that counts the number of fingers shown to the webcam in real time.

Using **MediaPipe** and **OpenCV**, the system detects hand landmarks and determines which fingers are raised, providing a visual overlay and numeric display.

The goal is to create a simple yet interactive gesture recognition system.

---

## 🎯 Features

* Real-time hand detection using MediaPipe
* Finger counting logic for all five fingers
* Visual overlay of finger images
* Display of the number of fingers on the screen
* FPS display for performance monitoring
* Works with webcam input

---

## 🧠 How it Works

1. The **handDetector** class detects hands in the webcam feed.
2. Landmarks of the hand are retrieved to determine the positions of fingertips.
3. The system checks which fingers are up:

   * Thumb is checked with x-coordinate comparison
   * Other fingers are checked with y-coordinate comparison
4. Total number of fingers raised is counted.
5. A corresponding finger image is displayed, and the total number is shown on screen.

---

## 🛠️ Technologies Used

* Python
* OpenCV (`cv2`)
* MediaPipe (`mediapipe`)
* NumPy (`numpy`)
* OS (`os`) and Time (`time`)

---

## 📂 Project Structure

```
FingerCountingProject/
│
├── FingerCountingProject.py   # Main finger counting script
├── HandTrackingModule.py      # Hand detection module
├── FingerImages/              # Finger images for overlay
├── .gitignore                 # Files to ignore for Git
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/FingerCountingProject.git
cd FingerCountingProject
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate    # Windows
```

### 3️⃣ Install dependencies

```bash
pip install opencv-python mediapipe numpy
```

---

## ▶️ Run the Project

```bash
python FingerCountingProject.py
```

* Make sure your webcam is connected:

```python
cap = cv2.VideoCapture(0)
```

* Show your hand to the camera and the program will count the number of fingers raised.
* A visual overlay image and numeric display show the total fingers.

---

## 🚀 Future Improvements

* Support multiple hands at the same time
* Add more gestures for interactive controls
* Integrate with other applications (volume control, games, etc.)
* Deploy on embedded devices (Raspberry Pi / Jetson)
* Add GUI for improved visual feedback

---

## 👩‍💻 Author

Isra Brahimi
Master’s student in Embedded Systems
Interested in Computer Vision, AI, and intelligent systems.

---

## ⭐ If you like this project

Give it a star on GitHub and feel free to fork it!
