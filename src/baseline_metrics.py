
import pandas as pd
from pathlib import Path

# Load validated appointment data
df = pd.read_csv("data/processed/appointments_validated.csv")

# Overall appointment KPIs
total_appointments = len(df)
total_no_shows = int(df["no_show"].sum())
no_show_rate = (total_no_shows / total_appointments) * 100

average_wait = df["wait_time_mins"].mean()
average_consultation = df["consultation_mins"].mean()

print("=" * 55)
print("OVERALL APPOINTMENT KPIs")
print("=" * 55)

print("Total appointments:", total_appointments)
print("No-show appointments:", total_no_shows)
print(f"No-show rate: {no_show_rate:.2f}%")
print(f"Average waiting time: {average_wait:.2f} minutes")
print(f"Average consultation time: {average_consultation:.2f} minutes")

# Department-wise analysis
department_metrics = df.groupby("department").agg(
    total_appointments=("appointment_id", "count"),
    no_shows=("no_show", "sum"),
    average_wait_mins=("wait_time_mins", "mean"),
    average_consultation_mins=("consultation_mins", "mean")
).reset_index()

department_metrics["no_show_rate_pct"] = (
    department_metrics["no_shows"] /
    department_metrics["total_appointments"] * 100
)

department_metrics = department_metrics.round(2)

print("\nDEPARTMENT-WISE PERFORMANCE")
print(department_metrics.to_string(index=False))

# Save results
output = Path("reports")
output.mkdir(exist_ok=True)

department_metrics.to_csv(
    output / "department_baseline_metrics.csv",
    index=False
)

print("\nDepartment metrics saved successfully!")
