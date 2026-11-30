import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

summary = (
    df.groupby(["patient_age_group", "specialty"], observed=False)
    .agg(
        total_appointments=("appointment_id", "count"),
        no_shows=("no_show", "sum")
    )
    .reset_index()
)

summary["no_show_rate_pct"] = (
    summary["no_shows"] /
    summary["total_appointments"].replace(0, pd.NA) * 100
).round(2)

print("AGE GROUP AND SPECIALTY ANALYSIS")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/age_specialty_analysis.csv",
    index=False
)

print("\nReport saved: reports/age_specialty_analysis.csv")