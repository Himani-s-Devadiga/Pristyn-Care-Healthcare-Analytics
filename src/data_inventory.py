
import pandas as pd
from pathlib import Path

# Project data directory
DATA_DIR = Path("data/raw")

files = [
    "da_healthcare_appointments.csv",
    "sunrise_patient_satisfaction.csv",
    "sunrise_resource_utilisation.csv"
]

for file in files:
    print("\n" + "=" * 65)
    print(f"DATASET: {file}")
    print("=" * 65)

    df = pd.read_csv(DATA_DIR / file)

    print("\nShape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:")
    print(df.duplicated().sum())

    print("\nFirst 5 records:")
    print(df.head())
