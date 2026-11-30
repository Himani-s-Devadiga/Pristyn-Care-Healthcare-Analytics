import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

summary = (
    df.groupby("appointment_hour")
    .agg(
        total_appointments=("appointment_id", "count"),
        no_shows=("no_show", "sum")
    )
    .reset_index()
)

summary["no_show_rate_pct"] = (
    summary["no_shows"] / summary["total_appointments"] * 100
).round(2)

summary = summary.sort_values("appointment_hour")

print("NO-SHOW ANALYSIS BY APPOINTMENT HOUR")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/appointment_hour_analysis.csv",
    index=False
)

print("\nReport saved: reports/appointment_hour_analysis.csv")