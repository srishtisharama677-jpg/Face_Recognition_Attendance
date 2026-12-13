-- 1. Daily Attendance Analysis

SELECT 
    date,
    COUNT(DISTINCT name) AS total_people
FROM attendance
GROUP BY date
ORDER BY date;
-- 2. Individual Attendance Summary

SELECT
    name,
    COUNT(*) AS total_attendance,
    MIN(date) AS first_attendance,
    MAX(date) AS last_attendance
FROM attendance
GROUP BY name
ORDER BY total_attendance DESC;
-- 3. Detailed Attendance Report

SELECT
    name,
    date,
    time
FROM attendance
ORDER BY date DESC, time DESC;