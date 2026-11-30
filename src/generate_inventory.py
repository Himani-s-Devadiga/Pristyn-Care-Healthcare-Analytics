
import pandas as pd
from pathlib import Path

data_dir = Path("data/raw")
output_dir = Path("reports")

datasets = [
    "da_healthcare_appointments.csv",
    "sunrise_patient_satisfaction.csv",
    "sunrise_resource_utilisation.csv"
]

inventory = []

for filename in datasets:
    df = pd.read_csv(data_dir / filename)

    inventory.append({
        "Dataset": filename,
        "Rows": len(df),
        "Columns": len(df.columns),
        "Missing Values": int(df.isna().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Column Names": ", ".join(df.columns)
    })

result = pd.DataFrame(inventory)
result.to_csv(output_dir / "data_inventory.csv", index=False)

print(result[[
    "Dataset", "Rows", "Columns",
    "Missing Values", "Duplicate Rows"
]].to_string(index=False))

print("\nData inventory saved successfully!")
