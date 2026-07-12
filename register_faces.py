"""
register_faces.py
------------------
Step 1 of the project.

Captures a student's face from the webcam and saves sample images
into dataset/<student_name>/ so they can later be used to train
(generate encodings for) the recognition system.

Usage:
    python register_faces.py
"""

import cv2
import os

DATASET_DIR = "dataset"
SAMPLES_TO_CAPTURE = 20


def register_new_face():
    name = input("Enter student name (no spaces, e.g. John_Doe): ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    student_dir = os.path.join(DATASET_DIR, name)
    os.makedirs(student_dir, exist_ok=True)

    # Haar cascade for quick face detection while capturing samples
    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cam = cv2.VideoCapture(0)
    if not cam.isOpened():
        print("Could not access the webcam. Check your camera connection.")
        return

    print("Look at the camera. Capturing images... Press 'q' to stop early.")
    count = 0

    while count < SAMPLES_TO_CAPTURE:
        ret, frame = cam.read()
        if not ret:
            print("Failed to grab frame from camera.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

        for (x, y, w, h) in faces:
            count += 1
            face_img = frame[y:y + h, x:x + w]
            img_path = os.path.join(student_dir, f"{name}_{count}.jpg")
            cv2.imwrite(img_path, face_img)

            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, f"Captured: {count}/{SAMPLES_TO_CAPTURE}",
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow("Registering Face - Press q to quit", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cam.release()
    cv2.destroyAllWindows()
    print(f"Done. Saved {count} images for '{name}' in '{student_dir}'.")


if __name__ == "__main__":
    register_new_face()
