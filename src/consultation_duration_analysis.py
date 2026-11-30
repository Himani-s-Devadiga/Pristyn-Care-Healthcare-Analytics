import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

summary = (
    df.groupby("no_show")
    .agg(
        total_appointments=("appointment_id", "count"),
        average_consultation_mins=("consultation_mins", "mean"),
        median_consultation_mins=("consultation_mins", "median")
    )
    .reset_index()
)

summary["attendance_status"] = summary["no_show"].map({
    0: "Attended",
    1: "No-show"
})

print("CONSULTATION DURATION BY ATTENDANCE STATUS")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/consultation_duration_analysis.csv",
    index=False
)

print("\nReport saved: reports/consultation_duration_analysis.csv")