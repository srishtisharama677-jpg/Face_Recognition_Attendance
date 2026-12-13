# Face Recognition Attendance System

A Python-based attendance management system that uses face recognition to identify registered individuals and automatically record their attendance.

## Project Overview

This project uses OpenCV for face detection and recognition, SQLite for attendance storage, and Tkinter for the graphical user interface.

## Features

- Face detection using OpenCV.
- Face image collection for registered individuals.
- LBPH-based face recognition.
- Automatic attendance recording with date and time.
- Unknown face detection.
- Duplicate attendance prevention for the same person on the same day.
- Attendance history with a total record count.
- User-friendly desktop interface.

## Technologies Used

- Python
- OpenCV
- NumPy
- SQLite
- Tkinter
- Pillow
- SQL

## Project Structure

```text
Face_Recognition_Attendance/
│
├── app.py
├── collect_faces.py
├── train_model.py
├── initialize_database.py
├── attendance_analysis.sql
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup and Installation

1. Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Open the project folder.

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Follow these steps in order:

**Step 1: Initialize the database**

```bash
python initialize_database.py
```

**Step 2: Collect face images**

```bash
python collect_faces.py
```

Enter the person's name and allow the camera to capture face images.

**Step 3: Train the recognition model**

```bash
python train_model.py
```

**Step 4: Start the application**

```bash
python app.py
```

Use the Start Camera, Stop Camera, and Attendance History buttons.

## Database

SQLite stores attendance records with the following fields:

- ID
- Name
- Date
- Time

The SQL analysis file includes queries for daily attendance, individual attendance summaries, and detailed attendance reports.

## Privacy and Limitations

Face images and attendance records are personal data. They should be collected only with consent and stored securely.

This project is an educational prototype and is not intended to replace a production-grade biometric attendance system.

## Author

MBA Data Analytics Student | Aspiring Data Analyst

## Application Screenshot

![Face Recognition Attendance System](attendance_system.png.jpeg)