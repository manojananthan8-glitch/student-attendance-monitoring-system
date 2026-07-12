# Automated Attendance Monitoring System

A mini project that automatically marks student attendance using **face recognition**
through a webcam, instead of manual roll calls. Detected faces are matched against a
pre-registered database of students, and attendance (name, date, time) is logged into
a CSV file automatically — each student is marked present only once per day.

## How it works

1. **Register faces** – Capture sample photos of each student's face using the webcam.
2. **Encode faces** – Convert those photos into numerical "face encodings" (a kind of
   face fingerprint) and save them.
3. **Recognize & mark attendance** – Run the live webcam feed; any recognized face is
   automatically logged into a CSV attendance sheet for that day.

## Tech stack

- Python 3
- OpenCV (`opencv-python`) – webcam access, image handling
- `face_recognition` library – face detection & recognition (built on dlib)
- CSV module – attendance storage (easy to open in Excel)

## Setup instructions

1. Install Python 3.8+ from python.org if you don't have it.
2. Clone or download this project, then open a terminal inside the folder.
3. Install dependencies:
   pip install -r requirements.txt

## How to run

Run these three scripts in order:

python register_faces.py
python encode_faces.py
python recognize_and_mark_attendance.py

Attendance gets saved automatically to attendance/attendance_YYYY-MM-DD.csv

## Author

Add your name, college, and roll number here before submitting.
