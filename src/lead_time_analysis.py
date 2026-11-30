
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["booking_date"] = pd.to_datetime(df["booking_date"])
df["appointment_date"] = pd.to_datetime(df["appointment_date"])

df["lead_time_days"] = (
    df["appointment_date"] - df["booking_date"]
).dt.days

# Group appointments by booking lead time
df["lead_time_group"] = pd.cut(
    df["lead_time_days"],
    bins=[0, 3, 7, 10, 14],
    labels=["1-3 days", "4-7 days", "8-10 days", "11-14 days"]
)

summary = (
    df.groupby("lead_time_group", observed=False)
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

output_path = Path("reports/lead_time_analysis.csv")
summary.to_csv(output_path, index=False)

print("NO-SHOW RATE BY BOOKING LEAD TIME")
print(summary.to_string(index=False))
print("\nReport saved to:", output_path)
