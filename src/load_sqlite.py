
import pandas as pd
import sqlite3
from pathlib import Path

# Paths
data_path = Path("data/processed/appointments_validated.csv")
db_path = Path("data/healthcare_analytics.db")

# Load validated data
df = pd.read_csv(data_path)

# Connect to SQLite
connection = sqlite3.connect(db_path)

# Load data into SQL table
df.to_sql(
    "appointments",
    connection,
    if_exists="replace",
    index=False
)

# Verify records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM appointments")
count = cursor.fetchone()[0]

print("SQLite database created successfully!")
print("Table: appointments")
print("Records loaded:", count)
print("Database:", db_path)

connection.close()
