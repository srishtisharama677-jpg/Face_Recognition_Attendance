
import cv2
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"
FACE_SIZE = (200, 200)
TOTAL_IMAGES = 30

name = input("Enter person's name: ").strip()

if not name:
    print("Name cannot be empty.")
    raise SystemExit

save_path = DATASET_DIR / name
save_path.mkdir(parents=True, exist_ok=True)

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open camera.")
    camera.release()
    raise SystemExit

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

count = 0

try:
    while count < TOTAL_IMAGES:

        success, frame = camera.read()

        if not success:
            print("Camera reading failed.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5
        )

        for (x, y, w, h) in faces:

            face = gray[y:y+h, x:x+w]
            face = cv2.resize(face, FACE_SIZE)

            count += 1

            image_path = save_path / f"face_{count}.jpg"
            cv2.imwrite(str(image_path), face)

            cv2.rectangle(
                frame, (x, y), (x+w, y+h), (0, 255, 0), 2
            )

            if count >= TOTAL_IMAGES:
                break

        cv2.putText(
            frame,
            f"Images: {count}/{TOTAL_IMAGES}",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow("Face Collection - Press Q to stop", frame)

        if cv2.waitKey(100) & 0xFF == ord("q"):
            break

finally:
    camera.release()
    cv2.destroyAllWindows()

print(f"Collected {count} face images for {name}.")
