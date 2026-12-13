
import cv2
import os

name = input("Enter your name: ")

save_path = os.path.join("dataset", name)
os.makedirs(save_path, exist_ok=True)

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

count = 0

while count < 30:
    success, frame = camera.read()

    if not success:
        print("Camera not detected")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray, 1.1, 5
    )

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]

        count += 1

        image_path = os.path.join(
            save_path, f"face_{count}.jpg"
        )

        cv2.imwrite(image_path, face)

        cv2.rectangle(
            frame, (x, y), (x+w, y+h), (0, 255, 0), 2
        )

    cv2.putText(
        frame, f"Images: {count}/30",
        (20, 30), cv2.FONT_HERSHEY_SIMPLEX,
        1, (0, 255, 0), 2
    )

    cv2.imshow("Face Collection", frame)

    if cv2.waitKey(300) == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print(f"Collected {count} face images.")
