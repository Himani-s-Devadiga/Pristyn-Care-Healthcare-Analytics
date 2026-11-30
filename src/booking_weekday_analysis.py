import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["booking_date"] = pd.to_datetime(df["booking_date"])
df["booking_weekday"] = df["booking_date"].dt.day_name()

summary = (
    df.groupby("booking_weekday")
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

summary["booking_weekday"] = pd.Categorical(
    summary["booking_weekday"],
    categories=weekday_order,
    ordered=True
)

summary = summary.sort_values("booking_weekday")

print("NO-SHOW ANALYSIS BY BOOKING WEEKDAY")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/booking_weekday_analysis.csv",
    index=False
)

print("\nReport saved: reports/booking_weekday_analysis.csv")