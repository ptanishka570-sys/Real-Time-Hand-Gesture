 🤖 GestureBot-CV: Real-Time Hand Tracking & Virtual Robot Control

A real-time computer vision application that uses a standard webcam to detect hand gestures, count raised fingers, and control the movement of a virtual robot on screen.

 ✨ Features

* Real-Time Finger Counting: Accurately detects and displays the number of raised fingers (0 to 5) inside an on-screen UI box in real time.
* Dynamic Robot Movement: Tracks the horizontal position of the user's hand—moving the hand left moves the virtual robot left, and moving right moves the robot right.
* Live Webcam Feed: Smooth, low-latency video processing with visual hand-landmark overlays.

 🛠️ Technologies Used

* Python 3.x
* OpenCV – For webcam video capture, UI drawing (finger count box), and rendering the virtual robot.
* MediaPipe – For real-time hand landmark detection and tracking.
* NumPy– For coordinate calculations and array handling.
