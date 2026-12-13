
import cv2
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

FACE_SIZE = (200, 200)
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")

faces = []
labels = []

label_id = 0
label_names = {}

if not DATASET_DIR.exists():
    raise FileNotFoundError("Dataset folder not found. Collect face images first.")

for person_folder in sorted(DATASET_DIR.iterdir()):

    if not person_folder.is_dir():
        continue

    person_faces = []

    for image_path in person_folder.iterdir():

        if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        image = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        image = cv2.resize(image, FACE_SIZE)
        person_faces.append(image)

    if not person_faces:
        print(f"No valid images found for {person_folder.name}. Skipping.")
        continue

    label_names[label_id] = person_folder.name

    faces.extend(person_faces)
    labels.extend([label_id] * len(person_faces))

    print(f"{person_folder.name}: {len(person_faces)} images")

    label_id += 1

if not faces:
    raise ValueError("No valid face images found in dataset.")

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(faces, np.array(labels))
recognizer.save(str(BASE_DIR / "face_model.yml"))

np.save(str(BASE_DIR / "labels.npy"), label_names)

print("\nModel trained successfully!")
print("Registered people:", label_names)
print("Total images used:", len(faces))
