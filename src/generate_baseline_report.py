
import pandas as pd
from pathlib import Path

reports = Path("reports")
reports.mkdir(exist_ok=True)

# Load source datasets
appointments = pd.read_csv(
    "data/processed/appointments_validated.csv"
)

satisfaction = pd.read_csv(
    "data/processed/satisfaction_validated.csv"
)

resources = pd.read_csv(
    "data/processed/resources_validated.csv"
)

# Appointment KPIs
appointment_kpis = {
    "Total Appointments": len(appointments),
    "No Show Appointments": int(appointments["no_show"].sum()),
    "No Show Rate (%)": round(
        appointments["no_show"].mean() * 100, 2
    ),
    "Average Waiting Time (mins)": round(
        appointments["wait_time_mins"].mean(), 2
    ),
    "Average Consultation Time (mins)": round(
        appointments["consultation_mins"].mean(), 2
    )
}

# Satisfaction KPIs
satisfaction_kpis = {
    "Survey Responses": len(satisfaction),
    "Average Satisfaction": round(
        satisfaction["overall_satisfaction"].mean(), 2
    ),
    "Would Recommend (%)": round(
        (satisfaction["would_recommend"] == "Yes").mean() * 100, 2
    ),
    "Missing Feedback Comments": int(
        satisfaction["feedback_comment"].isna().sum()
    )
}

# Resource KPIs
valid_resources = resources[
    ~resources["any_resource_anomaly"]
].copy()

resource_kpis = {
    "Total Resource Records": len(resources),
    "Anomalous Records": int(
        resources["any_resource_anomaly"].sum()
    ),
    "Records Without Flagged Anomalies": len(valid_resources),
    "Average Bed Utilisation (%)": round(
        (valid_resources["occupied_beds"] /
         valid_resources["total_beds"] * 100).mean(), 2
    ),
    "Average ICU Utilisation (%)": round(
        (valid_resources["icu_beds_occupied"] /
         valid_resources["icu_beds_total"] * 100).mean(), 2
    )
}

# Combine results
all_kpis = []

for category, metrics in [
    ("Appointments", appointment_kpis),
    ("Patient Satisfaction", satisfaction_kpis),
    ("Resource Utilisation", resource_kpis)
]:
    for metric, value in metrics.items():
        all_kpis.append({
            "Category": category,
            "Metric": metric,
            "Value": value
        })

report = pd.DataFrame(all_kpis)

report.to_csv(
    reports / "baseline_kpi_report.csv",
    index=False
)

print(report.to_string(index=False))
print("\nBaseline KPI report generated successfully!")
