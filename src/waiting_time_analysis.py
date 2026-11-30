import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

summary = (
    df.groupby("no_show")
    .agg(
        total_appointments=("appointment_id", "count"),
        average_wait_time=("wait_time_mins", "mean"),
        median_wait_time=("wait_time_mins", "median")
    )
    .reset_index()
)

summary["attendance_status"] = summary["no_show"].map({
    0: "Attended",
    1: "No-show"
})

print("WAITING TIME BY ATTENDANCE STATUS")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/waiting_time_analysis.csv",
    index=False
)

print("\nReport saved: reports/waiting_time_analysis.csv")