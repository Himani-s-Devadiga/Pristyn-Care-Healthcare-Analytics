
-- Pristyn Care Health
-- Baseline Appointment Analysis

-- 1. Total appointments
SELECT
    COUNT(*) AS total_appointments
FROM appointments;

-- 2. No-show count and percentage
SELECT
    COUNT(*) AS total_appointments,
    SUM(no_show) AS no_show_count,
    ROUND(AVG(no_show) * 100, 2) AS no_show_rate_pct
FROM appointments;

-- 3. Department-wise appointment performance
SELECT
    department,
    COUNT(*) AS total_appointments,
    SUM(no_show) AS no_shows,
    ROUND(AVG(no_show) * 100, 2) AS no_show_rate_pct,
    ROUND(AVG(wait_time_mins), 2) AS avg_wait_mins
FROM appointments
GROUP BY department
ORDER BY no_show_rate_pct DESC;

-- 4. Overall waiting and consultation time
SELECT
    ROUND(AVG(wait_time_mins), 2) AS avg_wait_mins,
    ROUND(AVG(consultation_mins), 2) AS avg_consultation_mins
FROM appointments;
