# Face-tracking
Real-time offline face tracking system using Python (OpenCV) and Arduino, featuring median coordinate filtering and 2-axis Pan-Tilt servo control over Serial.
# Real-Time Pan-Tilt Face Tracking System (OpenCV & Arduino)

An offline computer vision and robotics system built with **Python (OpenCV)** and **Arduino**. It detects and tracks a human face via webcam, stabilizes coordinates using a median filter, and drives a **2-axis Pan-Tilt servo mechanism** to keep the target centered.

---

## Key Features

* **Offline Face Detection:** Uses OpenCV's Haar Cascade classifier (`haarcascade_frontalface_default.xml`) for fast, real-time frontal face tracking.
* **Coordinate Stabilization (Median Filter):** Applies a 5-frame rolling median filter (`FILTER_SIZE = 5`) across bounding box coordinates `(x, y, w, h)` to eliminate jitter.
* **Movement Deadband Threshold:** Transmits new coordinates only when movement exceeds `5 pixels` (`MOUVEMENT_THRESHOLD = 5`), preventing serial buffer flooding and servo vibration.
* **2-Axis Pan-Tilt Actuation:** Maps camera frame coordinates (`640x480`) directly to servo angles (`0°–180°`) for smooth horizontal and vertical tracking.
* **Graceful Fallback Mode:** Continues running the computer vision tracking window even if the Arduino board is disconnected.

---

## Hardware Pinout (Arduino)

| Component | Arduino Pin | Function |
| :--- | :---: | :--- |
| **Pan Servo (X-Axis)** | `D9` (PWM) | Horizontal camera/turret movement |
| **Tilt Servo (Y-Axis)** | `D10` (PWM) | Vertical camera/turret movement |

*(Note: Both servos initialize to the center position `90°` on startup).*

---

## Serial Communication Protocol

* **Port & Baud Rate:** `COM3` at `9600 bps`
* **Data Format (Python → Arduino):** Comma-separated center coordinates terminated by a newline character (`\n`):
  ```text
  <center_x>,<center_y>\n
  ```
  *Example:* `320,240\n`

---

## Requirements & How to Run

### 1. Arduino Setup
1. Open the `.ino` file in the **Arduino IDE**.
2. Ensure the built-in `Servo` library is available.
3. Connect the Pan servo to Pin `9` and Tilt servo to Pin `10`, then upload the firmware.

### 2. Python Setup
1. Install the required libraries:
   ```bash
   pip install opencv-python numpy pyserial
   ```
2. Update `port='COM3'` in the Python script if your Arduino uses a different port.
3. Run the tracker:
   ```bash
   python face_tracker.py
   ```
   *(Press **`q`** to stop tracking and safely release the webcam)*.
