
import sqlite3
from pathlib import Path

db_path = Path("data/healthcare_analytics.db")
sql_path = Path("sql/appointment_analysis.sql")

connection = sqlite3.connect(db_path)

queries = [
    (
        "TOTAL APPOINTMENTS",
        """
        SELECT COUNT(*) AS total_appointments
        FROM appointments;
        """
    ),
    (
        "NO-SHOW ANALYSIS",
        """
        SELECT
            COUNT(*) AS total_appointments,
            SUM(no_show) AS no_show_count,
            ROUND(AVG(no_show) * 100, 2) AS no_show_rate_pct
        FROM appointments;
        """
    ),
    (
        "DEPARTMENT PERFORMANCE",
        """
        SELECT
            department,
            COUNT(*) AS total_appointments,
            SUM(no_show) AS no_shows,
            ROUND(AVG(no_show) * 100, 2) AS no_show_rate_pct,
            ROUND(AVG(wait_time_mins), 2) AS avg_wait_mins
        FROM appointments
        GROUP BY department
        ORDER BY no_show_rate_pct DESC;
        """
    ),
    (
        "WAITING AND CONSULTATION TIMES",
        """
        SELECT
            ROUND(AVG(wait_time_mins), 2) AS avg_wait_mins,
            ROUND(AVG(consultation_mins), 2) AS avg_consultation_mins
        FROM appointments;
        """
    )
]

for title, query in queries:
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    cursor = connection.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()

print("\nSQL analysis completed!")
