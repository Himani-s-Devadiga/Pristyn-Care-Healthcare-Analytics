
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

# Specialty-level analysis
summary = (
    df.groupby("specialty")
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

summary = summary.sort_values(
    "no_show_rate_pct",
    ascending=False
)

highest_rate = summary.iloc[0]["no_show_rate_pct"]
lowest_rate = summary.iloc[-1]["no_show_rate_pct"]

rate_difference = round(highest_rate - lowest_rate, 2)

output_path = Path("reports/specialty_deep_dive.csv")
summary.to_csv(output_path, index=False)

print("SPECIALTY DEEP-DIVE ANALYSIS")
print(summary.to_string(index=False))

print("\nHighest no-show rate:",
      summary.iloc[0]["specialty"],
      f"({highest_rate}%)")

print("Lowest no-show rate:",
      summary.iloc[-1]["specialty"],
      f"({lowest_rate}%)")

print("Difference between highest and lowest rates:",
      f"{rate_difference} percentage points")

print("\nReport saved to:", output_path)
