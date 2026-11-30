
import pandas as pd
from pathlib import Path

# Load appointment data
DATA_PATH = Path("data/raw/da_healthcare_appointments.csv")
OUTPUT_DIR = Path("reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_PATH)

# Segmentation variables
segments = [
    "department",
    "specialty",
    "insurance_type",
    "patient_age_group"
]

results = []

for column in segments:
    summary = (
        df.groupby(column, dropna=False)
        .agg(
            total_appointments=("appointment_id", "count"),
            no_show_appointments=("no_show", "sum")
        )
        .reset_index()
    )

    summary["no_show_rate_pct"] = (
        summary["no_show_appointments"]
        / summary["total_appointments"] * 100
    ).round(2)

    summary.insert(0, "segment_type", column)
    summary = summary.rename(columns={column: "segment"})

    results.append(summary)

final_results = pd.concat(results, ignore_index=True)

output_path = OUTPUT_DIR / "no_show_segmentation.csv"
final_results.to_csv(output_path, index=False)

print("NO-SHOW SEGMENTATION ANALYSIS")
print(final_results.to_string(index=False))
print(f"\nReport saved to: {output_path}")
