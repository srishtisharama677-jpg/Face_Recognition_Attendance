
import tkinter as tk
from tkinter import ttk, messagebox
import cv2
import numpy as np
import sqlite3
from datetime import datetime
from pathlib import Path
from PIL import Image, ImageTk

# ---------------- CONFIGURATION ----------------

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "attendance.db"
MODEL_PATH = BASE_DIR / "face_model.yml"
LABELS_PATH = BASE_DIR / "labels.npy"

FACE_SIZE = (200, 200)
RECOGNITION_THRESHOLD = 70

# ------------------------------------------------


# Initialize database
def initialize_database():

    with sqlite3.connect(DB_PATH) as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                date TEXT NOT NULL,
                time TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_unique_attendance
            ON attendance(name, date)
        """)


class AttendanceApp:

    def __init__(self, root, recognizer, label_names, face_cascade):

        self.root = root
        self.recognizer = recognizer
        self.label_names = label_names
        self.face_cascade = face_cascade

        self.root.title("Face Recognition Attendance System")
        self.root.geometry("950x750")
        self.root.configure(bg="#f2f4f7")

        self.camera = None
        self.running = False
        self.processed_names = set()
        self.frame_job = None

        # Heading
        tk.Label(
            root,
            text="Face Recognition Attendance System",
            font=("Arial", 22, "bold"),
            bg="#f2f4f7",
            fg="#202b45"
        ).pack(pady=20)

        # Status
        self.status = tk.Label(
            root,
            text="System Status: Ready",
            font=("Arial", 13),
            bg="#f2f4f7",
            fg="green"
        )
        self.status.pack(pady=10)

        # Camera display
        self.video_label = tk.Label(
            root,
            text="Camera is currently OFF",
            font=("Arial", 16),
            bg="#202b45",
            fg="white"
        )
        self.video_label.pack(pady=15)

        # Buttons
        buttons = tk.Frame(root, bg="#f2f4f7")
        buttons.pack(pady=15)

        tk.Button(
            buttons,
            text="Start Camera",
            command=self.start_camera,
            bg="#198754",
            fg="white",
            font=("Arial", 12, "bold"),
            width=17
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            buttons,
            text="Stop Camera",
            command=self.stop_camera,
            bg="#dc3545",
            fg="white",
            font=("Arial", 12, "bold"),
            width=17
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            buttons,
            text="Attendance History",
            command=self.show_attendance,
            bg="#0d6efd",
            fg="white",
            font=("Arial", 12, "bold"),
            width=20
        ).grid(row=0, column=2, padx=10)

        # Total attendance
        self.total_label = tk.Label(
            root,
            text="Total Attendance Records: 0",
            font=("Arial", 12, "bold"),
            bg="#f2f4f7",
            fg="#202b45"
        )
        self.total_label.pack(pady=10)

        self.update_total()

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_app
        )

    # Mark attendance
    def mark_attendance(self, name):

        today = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")

        try:

            with sqlite3.connect(DB_PATH) as conn:

                cursor = conn.cursor()

                cursor.execute(
                    """
                    INSERT OR IGNORE INTO attendance
                    (name, date, time)
                    VALUES (?, ?, ?)
                    """,
                    (name, today, current_time)
                )

                if cursor.rowcount == 1:

                    self.status.config(
                        text=f"Attendance marked: {name} at {current_time}",
                        fg="green"
                    )

                else:

                    self.status.config(
                        text=f"{name}: Already marked today",
                        fg="blue"
                    )

            self.update_total()

        except sqlite3.Error as error:

            self.status.config(
                text=f"Database error: {error}",
                fg="red"
            )

    # Update total records
    def update_total(self):

        try:

            with sqlite3.connect(DB_PATH) as conn:

                cursor = conn.cursor()

                cursor.execute(
                    "SELECT COUNT(*) FROM attendance"
                )

                total = cursor.fetchone()[0]

            self.total_label.config(
                text=f"Total Attendance Records: {total}"
            )

        except sqlite3.Error as error:

            self.status.config(
                text=f"Database error: {error}",
                fg="red"
            )

    # Start camera
    def start_camera(self):

        if self.running:
            return

        try:

            self.camera = cv2.VideoCapture(0)

            if not self.camera.isOpened():

                self.camera.release()
                self.camera = None

                messagebox.showerror(
                    "Camera Error",
                    "Unable to open webcam."
                )

                return

            self.running = True
            self.processed_names.clear()

            self.status.config(
                text="Camera is running",
                fg="green"
            )

            self.update_camera()

        except cv2.error as error:

            self.stop_camera()

            messagebox.showerror(
                "Camera Error",
                str(error)
            )

    # Live camera and face recognition
    def update_camera(self):

        if not self.running:
            return

        try:

            success, frame = self.camera.read()

            if not success:

                self.stop_camera()

                self.status.config(
                    text="Camera reading failed",
                    fg="red"
                )

                return

            gray = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2GRAY
            )

            faces = self.face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(80, 80)
            )

            for (x, y, w, h) in faces:

                face = gray[y:y+h, x:x+w]
                face = cv2.resize(face, FACE_SIZE)

                label, confidence = self.recognizer.predict(face)

                # Recognize known people
                if (
                    confidence <= RECOGNITION_THRESHOLD
                    and label in self.label_names
                ):

                    name = self.label_names[label]
                    color = (0, 255, 0)

                    if name not in self.processed_names:

                        self.mark_attendance(name)
                        self.processed_names.add(name)

                else:

                    name = "Unknown"
                    color = (0, 0, 255)

                # Draw face rectangle
                cv2.rectangle(
                    frame,
                    (x, y),
                    (x+w, y+h),
                    color,
                    2
                )

                # Display name
                cv2.putText(
                    frame,
                    name,
                    (x, max(y-10, 25)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    color,
                    2
                )

            # Convert frame for Tkinter
            frame = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            image = Image.fromarray(frame)
            image = image.resize((700, 440))

            photo = ImageTk.PhotoImage(image=image)

            self.video_label.config(
                image=photo,
                text=""
            )

            self.video_label.image = photo

            self.frame_job = self.root.after(
                15,
                self.update_camera
            )

        except (cv2.error, sqlite3.Error, tk.TclError) as error:

            self.stop_camera()

            self.status.config(
                text=f"System error: {error}",
                fg="red"
            )

    # Stop camera
    def stop_camera(self):

        self.running = False

        if self.frame_job is not None:

            try:
                self.root.after_cancel(self.frame_job)

            except tk.TclError:
                pass

            self.frame_job = None

        if self.camera is not None:

            self.camera.release()
            self.camera = None

        self.video_label.config(
            image="",
            text="Camera is currently OFF"
        )

        self.video_label.image = None

        self.status.config(
            text="System Status: Camera Stopped",
            fg="red"
        )

    # Attendance history
    def show_attendance(self):

        history_window = tk.Toplevel(self.root)

        history_window.title("Attendance History")
        history_window.geometry("750x450")

        tk.Label(
            history_window,
            text="Attendance Records",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        table = ttk.Treeview(
            history_window,
            columns=("Name", "Date", "Time"),
            show="headings"
        )

        table.heading("Name", text="Name")
        table.heading("Date", text="Date")
        table.heading("Time", text="Check-in Time")

        table.column("Name", width=250)
        table.column("Date", width=200)
        table.column("Time", width=200)

        table.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        try:

            with sqlite3.connect(DB_PATH) as conn:

                cursor = conn.cursor()

                cursor.execute(
                    """
                    SELECT name, date, time
                    FROM attendance
                    ORDER BY date DESC, time DESC
                    """
                )

                records = cursor.fetchall()

            for record in records:

                table.insert(
                    "",
                    "end",
                    values=record
                )

            tk.Label(
                history_window,
                text=f"Total Records: {len(records)}",
                font=("Arial", 12, "bold")
            ).pack(pady=10)

        except sqlite3.Error as error:

            messagebox.showerror(
                "Database Error",
                str(error),
                parent=history_window
            )

    # Close application
    def close_app(self):

        self.stop_camera()
        self.root.destroy()


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":

    root = tk.Tk()

    try:

        initialize_database()

        if not MODEL_PATH.exists() or not LABELS_PATH.exists():

            raise FileNotFoundError(
                "Trained model files are missing. "
                "Run train_model.py first."
            )

        if not hasattr(cv2, "face"):

            raise RuntimeError(
                "OpenCV face module is missing. "
                "Install opencv-contrib-python."
            )

        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.read(str(MODEL_PATH))

        label_names = np.load(
            LABELS_PATH,
            allow_pickle=True
        ).item()

        label_names = {
            int(label): str(name)
            for label, name in label_names.items()
        }

        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

        if face_cascade.empty():

            raise RuntimeError(
                "Face detection model could not be loaded."
            )

        app = AttendanceApp(
            root,
            recognizer,
            label_names,
            face_cascade
        )

        root.mainloop()

    except Exception as error:

        messagebox.showerror(
            "Application Error",
            str(error),
            parent=root
        )

        root.destroy()
