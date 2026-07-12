"""
encode_faces.py
----------------
Step 2 of the project.

Reads every student's images from dataset/<student_name>/,
generates a 128-d face encoding for each image using the
face_recognition library, and saves all encodings + names
into encodings/encodings.pickle.

Run this again every time you register a new student.

Usage:
    python encode_faces.py
"""

import face_recognition
import os
import pickle

DATASET_DIR = "dataset"
ENCODINGS_PATH = "encodings/encodings.pickle"


def encode_dataset():
    known_encodings = []
    known_names = []

    student_folders = [
        d for d in os.listdir(DATASET_DIR)
        if os.path.isdir(os.path.join(DATASET_DIR, d))
    ]

    if not student_folders:
        print("No student folders found in 'dataset/'. Run register_faces.py first.")
        return

    for name in student_folders:
        student_dir = os.path.join(DATASET_DIR, name)
        image_files = [f for f in os.listdir(student_dir)
                       if f.lower().endswith((".jpg", ".jpeg", ".png"))]

        print(f"Processing {name}: {len(image_files)} images")

        for image_file in image_files:
            image_path = os.path.join(student_dir, image_file)
            image = face_recognition.load_image_file(image_path)

            boxes = face_recognition.face_locations(image, model="hog")
            encodings = face_recognition.face_encodings(image, boxes)

            for encoding in encodings:
                known_encodings.append(encoding)
                known_names.append(name)

    data = {"encodings": known_encodings, "names": known_names}
    os.makedirs("encodings", exist_ok=True)
    with open(ENCODINGS_PATH, "wb") as f:
        pickle.dump(data, f)

    print(f"Encoding complete. Saved {len(known_encodings)} encodings to {ENCODINGS_PATH}")


if __name__ == "__main__":
    encode_dataset()
