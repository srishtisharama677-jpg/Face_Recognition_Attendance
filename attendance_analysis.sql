
-- ============================================
-- FACE RECOGNITION ATTENDANCE SYSTEM
-- SQL ATTENDANCE ANALYSIS
-- ============================================


-- 1. Daily Attendance Analysis
-- Counts the number of unique people present each day.

SELECT
    date,
    COUNT(DISTINCT name) AS total_people
FROM attendance
GROUP BY date
ORDER BY date;


-- 2. Individual Attendance Summary
-- Shows total attendance and first/last attendance dates for each person.

SELECT
    name,
    COUNT(*) AS total_attendance,
    MIN(date) AS first_attendance,
    MAX(date) AS last_attendance
FROM attendance
GROUP BY name
ORDER BY total_attendance DESC;


-- 3. Detailed Attendance Report
-- Displays all attendance records, newest first.

SELECT
    name,
    date,
    time
FROM attendance
ORDER BY date DESC, time DESC;


-- 4. Monthly Attendance Analysis
-- Shows total attendance records for each month.

SELECT
    strftime('%Y-%m', date) AS attendance_month,
    COUNT(*) AS total_attendance
FROM attendance
GROUP BY attendance_month
ORDER BY attendance_month;


-- 5. Attendance Count by Person and Date
-- Shows how many records each person has on each date.

SELECT
    date,
    name,
    COUNT(*) AS attendance_count
FROM attendance
GROUP BY date, name
ORDER BY date DESC, name;


-- 6. Duplicate Attendance Check
-- Identifies people with more than one attendance record on the same date.

SELECT
    name,
    date,
    COUNT(*) AS duplicate_count
FROM attendance
GROUP BY name, date
HAVING COUNT(*) > 1
ORDER BY date DESC;
