import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["appointment_date"] = pd.to_datetime(df["appointment_date"])
df["appointment_weekday"] = df["appointment_date"].dt.day_name()

summary = (
    df.groupby("appointment_weekday")
    .agg(
        total_appointments=("appointment_id", "count"),
        no_shows=("no_show", "sum")
    )
    .reset_index()
)

summary["no_show_rate_pct"] = (
    summary["no_shows"] /
    summary["total_appointments"] * 100
).round(2)

weekday_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

summary["appointment_weekday"] = pd.Categorical(
    summary["appointment_weekday"],
    categories=weekday_order,
    ordered=True
)

summary = summary.sort_values("appointment_weekday")

print("NO-SHOW ANALYSIS BY APPOINTMENT WEEKDAY")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/appointment_weekday_analysis.csv",
    index=False
)

print("\nReport saved: reports/appointment_weekday_analysis.csv")