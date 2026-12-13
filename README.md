# Face Recognition Attendance System

A Python-based attendance management system that uses face recognition to identify registered individuals and automatically record their attendance.

## Project Overview

This project uses OpenCV for face detection and LBPH-based face recognition, SQLite for attendance storage, and Tkinter for the graphical user interface.

The system allows users to register faces, train a recognition model, and record attendance automatically.

## Features

- Face detection using OpenCV.
- Face image collection for registered individuals.
- LBPH-based face recognition.
- Automatic attendance recording with date and time.
- Unknown face detection.
- Duplicate attendance prevention for the same person on the same day.
- Attendance history with total record count.
- Desktop interface built using Tkinter.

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

### 1. Clone the repository

```bash
git clone https://github.com/srishtisharama677-jpg/Face_Recognition_Attendance.git
```

### 2. Open the project folder

```bash
cd Face_Recognition_Attendance
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Install the required libraries

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Make sure your computer has Python installed and a working webcam.

## How to Run

Run the following scripts in order using the virtual environment.

### Step 1: Initialize the database

```powershell
.\.venv\Scripts\python.exe initialize_database.py
```

### Step 2: Collect face images

```powershell
.\.venv\Scripts\python.exe collect_faces.py
```

Enter the person's name and allow the camera to capture face images.

### Step 3: Train the recognition model

```powershell
.\.venv\Scripts\python.exe train_model.py
```

The model is trained using the collected face images.

### Step 4: Start the application

```powershell
.\.venv\Scripts\python.exe app.py
```

Use the Start Camera, Stop Camera, and Attendance History buttons to operate the application.

## Database

SQLite stores attendance records with the following fields:

- ID
- Name
- Date
- Time

The `attendance_analysis.sql` file contains queries for:

- Daily attendance analysis.
- Individual attendance summaries.
- Detailed attendance reports.

## Privacy and Limitations

- Face images and attendance records are personal data and should only be collected with consent.
- The dataset, trained model, and attendance database are excluded from the public repository.
- Recognition performance may vary depending on lighting, camera quality, and face positioning.
- This project is an educational prototype and is not intended to replace a production-grade biometric attendance system.

## Application Screenshot

![Face Recognition Attendance System](attendance_system.png.jpeg)

## Author

MBA Data Analytics Student | Aspiring Data Analyst
