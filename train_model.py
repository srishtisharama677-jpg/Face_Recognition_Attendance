
import cv2
import os
import numpy as np

dataset_path = "dataset"

faces = []
labels = []

label_id = 0
label_names = {}

for person_name in os.listdir(dataset_path):

    person_path = os.path.join(dataset_path, person_name)

    if not os.path.isdir(person_path):
        continue

    label_names[label_id] = person_name

    for image_name in os.listdir(person_path):
        if not image_name.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        image_path = os.path.join(person_path, image_name)

        image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

        if image is None:
            continue

        faces.append(image)
        labels.append(label_id)

    label_id += 1

if not faces:
    raise ValueError("No face images found in dataset.")

recognizer = cv2.face.LBPHFaceRecognizer_create()

recognizer.train(faces, np.array(labels))

recognizer.save("face_model.yml")

np.save("labels.npy", label_names)

print("Model trained successfully!")
print("People registered:", label_names)
print("Total images used:", len(faces))
