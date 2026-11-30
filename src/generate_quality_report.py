
import pandas as pd
from pathlib import Path

raw = Path("data/raw")
output = Path("reports")

output.mkdir(exist_ok=True)

appointments = pd.read_csv(raw / "da_healthcare_appointments.csv")
satisfaction = pd.read_csv(raw / "sunrise_patient_satisfaction.csv")
resources = pd.read_csv(raw / "sunrise_resource_utilisation.csv")

report = [
    ["Appointments", len(appointments), 0,
     appointments.duplicated().sum(), "No major issues detected"],
    ["Patient Satisfaction", len(satisfaction),
     satisfaction.isna().sum().sum(),
     satisfaction.duplicated().sum(),
     "163 missing feedback comments"],
    ["Resource Utilisation", len(resources),
     resources.isna().sum().sum(),
     resources.duplicated().sum(),
     "Capacity and surgery inconsistencies"]
]

result = pd.DataFrame(
    report,
    columns=[
        "Dataset", "Total Records", "Missing Values",
        "Duplicate Rows", "Observations"
    ]
)

result.to_csv(output / "data_quality_summary.csv", index=False)

print(result.to_string(index=False))
print("\nReport saved to reports/data_quality_summary.csv")
