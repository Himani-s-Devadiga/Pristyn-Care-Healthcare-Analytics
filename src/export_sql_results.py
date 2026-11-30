
import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path("data/healthcare_analytics.db")
output_path = Path("reports/sql_department_analysis.csv")

connection = sqlite3.connect(db_path)

query = """
SELECT
    department,
    COUNT(*) AS total_appointments,
    SUM(no_show) AS no_shows,
    ROUND(AVG(no_show) * 100, 2) AS no_show_rate_pct,
    ROUND(AVG(wait_time_mins), 2) AS avg_wait_mins,
    ROUND(AVG(consultation_mins), 2) AS avg_consultation_mins
FROM appointments
GROUP BY department
ORDER BY no_show_rate_pct DESC;
"""

df = pd.read_sql_query(query, connection)
df.to_csv(output_path, index=False)

print(df.to_string(index=False))
print("\nSQL report exported successfully!")
print("Saved to:", output_path)

connection.close()
