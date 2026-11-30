
import pandas as pd
from pathlib import Path

DATA = Path("data/raw")

appointments = pd.read_csv(DATA / "da_healthcare_appointments.csv")
satisfaction = pd.read_csv(DATA / "sunrise_patient_satisfaction.csv")
resources = pd.read_csv(DATA / "sunrise_resource_utilisation.csv")

print("\n========== APPOINTMENT CHECKS ==========")

print("No-show values:")
print(appointments["no_show"].value_counts(dropna=False))

print("\nBooking hours outside 0-23:")
print((~appointments["booking_hour"].between(0, 23)).sum())

print("Appointment hours outside 0-23:")
print((~appointments["appointment_hour"].between(0, 23)).sum())

print("Negative waiting times:")
print((appointments["wait_time_mins"] < 0).sum())

print("Negative consultation times:")
print((appointments["consultation_mins"] < 0).sum())

print("\n========== SATISFACTION CHECKS ==========")

rating_columns = [
    "doctor_rating",
    "nurse_rating",
    "cleanliness_rating",
    "billing_clarity_rating",
    "overall_satisfaction"
]

for col in rating_columns:
    print(f"{col} values: {sorted(satisfaction[col].dropna().unique())}")

print("\nRecommendation categories:")
print(satisfaction["would_recommend"].value_counts(dropna=False))

print("\nMissing feedback percentage:")
print(round(satisfaction["feedback_comment"].isna().mean() * 100, 2), "%")

print("\n========== RESOURCE CHECKS ==========")

print("Occupied beds exceeding total beds:")
print((resources["occupied_beds"] > resources["total_beds"]).sum())

print("ICU occupied beds exceeding ICU capacity:")
print((resources["icu_beds_occupied"] > resources["icu_beds_total"]).sum())

print("Completed surgeries exceeding scheduled:")
print((resources["surgeries_completed"] > resources["surgeries_scheduled"]).sum())

print("Invalid doctor attendance percentages:")
print((~resources["doctor_attendance_pct"].between(0, 100)).sum())

print("Invalid nurse attendance percentages:")
print((~resources["nurse_attendance_pct"].between(0, 100)).sum())

print("\n========== DATE VALIDATION ==========")

date_columns = {
    "Appointments": (appointments, ["booking_date", "appointment_date"]),
    "Satisfaction": (satisfaction, ["survey_date"]),
    "Resources": (resources, ["date"])
}

for dataset_name, (df, columns) in date_columns.items():
    for col in columns:
        parsed = pd.to_datetime(df[col], errors="coerce")
        print(f"{dataset_name} - {col}: {parsed.isna().sum()} invalid dates")
