# Face Recognition Attendance System

This project is a simple attendance system built using Python. It uses a webcam to detect and recognize registered faces and records their attendance in an SQLite database.

I built this project to explore how face recognition can be used to automate attendance recording.

## What the Project Does

- Captures face images using a webcam.
- Trains a face recognition model using LBPH.
- Recognizes registered people through the camera.
- Marks attendance with the current date and time.
- Identifies faces that are not registered.
- Prevents the same person from being marked present more than once on the same day.
- Displays previous attendance records.

## Tools and Technologies

- Python
- OpenCV
- NumPy
- SQLite
- Tkinter
- Pillow
- SQL

## Project Files

```text
Face_Recognition_Attendance/
│
├── app.py
├── collect_faces.py
├── train_model.py
├── initialize_database.py
├── attendance_analysis.sql
├── requirements.txt
├── attendance_system.png.jpeg
├── README.md
└── .gitignore
```

The face images, trained model and database are created locally when the project is run. They are not included in this repository.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/srishtisharama677-jpg/Face_Recognition_Attendance.git
cd Face_Recognition_Attendance
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Install the libraries

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Run the files in this order

**Initialize the database**

```powershell
.\.venv\Scripts\python.exe initialize_database.py
```

**Collect face images**

```powershell
.\.venv\Scripts\python.exe collect_faces.py
```

Enter the person's name and let the webcam capture their face images. Repeat for each person you want to register.

**Train the model**

```powershell
.\.venv\Scripts\python.exe train_model.py
```

**Run the application**

```powershell
.\.venv\Scripts\python.exe app.py
```

A working webcam is required to use the application.

## SQL Analysis

I also included an SQL file with queries to analyse the attendance data:

- Daily attendance count.
- Attendance summary for each person.
- Detailed attendance records.
- Monthly attendance trends.
- Attendance by person and date.
- Duplicate record checks.

## Screenshot

![Face Recognition Attendance System](attendance_system.png.jpeg)

## Note

This is a learning project. Recognition results can vary depending on lighting, camera quality and face positioning. Face images and attendance records should only be collected with consent.