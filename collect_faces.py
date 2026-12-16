
import cv2
from pathlib import Path

# ---------------- CONFIGURATION ----------------

BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

FACE_SIZE = (200, 200)
TOTAL_IMAGES = 30
CAPTURE_INTERVAL = 5

# ------------------------------------------------

name = input("Enter person's name: ").strip()

if not name:
    print("Error: Name cannot be empty.")
    raise SystemExit

# Prevent invalid folder names
if any(char in name for char in '<>:"/\\|?*'):
    print("Error: Name contains invalid characters.")
    raise SystemExit

save_path = DATASET_DIR / name
save_path.mkdir(parents=True, exist_ok=True)

# Find existing images to avoid overwriting them
existing_numbers = []

for image in save_path.glob("face_*.jpg"):
    try:
        number = int(image.stem.split("_")[1])
        existing_numbers.append(number)
    except (ValueError, IndexError):
        continue

next_image_number = max(existing_numbers, default=0) + 1

print(f"\nCollecting face images for: {name}")
print(f"Existing images: {len(existing_numbers)}")
print(f"New images to collect: {TOTAL_IMAGES}")
print("Keep only one person in front of the camera.")
print("Press Q to stop collection.\n")

# Initialize camera
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open camera.")
    camera.release()
    raise SystemExit

# Load face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    print("Error: Could not load face detector.")
    camera.release()
    raise SystemExit

count = 0
frame_count = 0

try:
    while count < TOTAL_IMAGES:

        success, frame = camera.read()

        if not success:
            print("Error: Camera reading failed.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(80, 80)
        )

        # Capture only when exactly one face is detected
        if len(faces) == 1:

            (x, y, w, h) = faces[0]

            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            frame_count += 1

            # Capture every few frames
            if frame_count % CAPTURE_INTERVAL == 0:

                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, FACE_SIZE)

                image_path = save_path / (
                    f"face_{next_image_number + count}.jpg"
                )

                saved = cv2.imwrite(str(image_path), face)

                if saved:
                    count += 1
                    print(f"Saved image {count}/{TOTAL_IMAGES}")
                else:
                    print("Warning: Could not save image.")

        elif len(faces) > 1:
            cv2.putText(
                frame,
                "Multiple faces detected! Only one person allowed.",
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 255),
                2
            )

        else:
            cv2.putText(
                frame,
                "No face detected",
                (20, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

        cv2.putText(
            frame,
            f"Images: {count}/{TOTAL_IMAGES}",
            (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

        cv2.imshow("Face Collection - Press Q to stop", frame)

        if cv2.waitKey(100) & 0xFF == ord("q"):
            print("Collection stopped by user.")
            break

finally:
    camera.release()
    cv2.destroyAllWindows()

print("\n--------------------------------")
print(f"Person: {name}")
print(f"New images collected: {count}")
print(f"Total images in folder: {len(list(save_path.glob('face_*.jpg')))}")
print("--------------------------------")
