
import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "data/processed/resources_validated.csv"
)

print("=" * 55)
print("RESOURCE UTILISATION ANALYSIS")
print("=" * 55)

print("\nTOTAL RECORDS:", len(df))

valid = df[~df["any_resource_anomaly"]].copy()

print("Records with anomalies:",
      df["any_resource_anomaly"].sum())
print("Records without flagged anomalies:", len(valid))

# Bed utilisation
valid["bed_utilisation_pct"] = (
    valid["occupied_beds"] / valid["total_beds"] * 100
)

# ICU utilisation
valid["icu_utilisation_pct"] = (
    valid["icu_beds_occupied"] /
    valid["icu_beds_total"] * 100
)

# Surgery completion rate
valid["surgery_completion_pct"] = (
    valid["surgeries_completed"] /
    valid["surgeries_scheduled"].replace(0, pd.NA) * 100
)

print("\nMETRICS FROM RECORDS WITHOUT FLAGGED ANOMALIES")

print("Average bed utilisation:",
      round(valid["bed_utilisation_pct"].mean(), 2), "%")

print("Average ICU utilisation:",
      round(valid["icu_utilisation_pct"].mean(), 2), "%")

print("Average surgery completion rate:",
      round(valid["surgery_completion_pct"].mean(), 2), "%")

print("\nOVERALL RESOURCE METRICS")

print("Average doctor attendance:",
      round(df["doctor_attendance_pct"].mean(), 2), "%")

print("Average nurse attendance:",
      round(df["nurse_attendance_pct"].mean(), 2), "%")

print("Average patient waiting time:",
      round(df["avg_patient_wait_mins"].mean(), 2), "minutes")

print("Total readmissions:",
      df["readmission_count"].sum())

# Save summary
summary = pd.DataFrame([{
    "Total Records": len(df),
    "Anomalous Records": int(df["any_resource_anomaly"].sum()),
    "Valid Records": len(valid),
    "Average Bed Utilisation (%)": round(
        valid["bed_utilisation_pct"].mean(), 2
    ),
    "Average ICU Utilisation (%)": round(
        valid["icu_utilisation_pct"].mean(), 2
    ),
    "Average Surgery Completion (%)": round(
        valid["surgery_completion_pct"].mean(), 2
    )
}])

Path("reports").mkdir(exist_ok=True)

summary.to_csv(
    "reports/resource_baseline_metrics.csv",
    index=False
)

print("\nResource metrics saved successfully!")
