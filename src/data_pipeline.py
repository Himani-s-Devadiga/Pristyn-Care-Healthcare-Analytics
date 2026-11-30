
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
appointments = pd.read_csv(RAW_DIR / "da_healthcare_appointments.csv")
satisfaction = pd.read_csv(RAW_DIR / "sunrise_patient_satisfaction.csv")
resources = pd.read_csv(RAW_DIR / "sunrise_resource_utilisation.csv")

# 1. Appointment validation
appointments["booking_date"] = pd.to_datetime(
    appointments["booking_date"], errors="coerce"
)
appointments["appointment_date"] = pd.to_datetime(
    appointments["appointment_date"], errors="coerce"
)

appointments["invalid_wait_time"] = appointments["wait_time_mins"] < 0
appointments["invalid_consultation_time"] = appointments["consultation_mins"] < 0

# 2. Satisfaction validation
rating_columns = [
    "doctor_rating",
    "nurse_rating",
    "cleanliness_rating",
    "billing_clarity_rating",
    "overall_satisfaction"
]

for column in rating_columns:
    satisfaction[f"invalid_{column}"] = ~satisfaction[column].between(1, 5)

# Preserve missing feedback comments
satisfaction["feedback_missing"] = satisfaction["feedback_comment"].isna()

# 3. Resource anomaly flags
resources["bed_violation"] = (
    resources["occupied_beds"] > resources["total_beds"]
)

resources["icu_violation"] = (
    resources["icu_beds_occupied"] > resources["icu_beds_total"]
)

resources["surgery_violation"] = (
    resources["surgeries_completed"] > resources["surgeries_scheduled"]
)

resources["any_resource_anomaly"] = resources[
    ["bed_violation", "icu_violation", "surgery_violation"]
].any(axis=1)

# Save processed datasets
appointments.to_csv(
    PROCESSED_DIR / "appointments_validated.csv", index=False
)

satisfaction.to_csv(
    PROCESSED_DIR / "satisfaction_validated.csv", index=False
)

resources.to_csv(
    PROCESSED_DIR / "resources_validated.csv", index=False
)

# Validation summary
print("APPOINTMENT VALIDATION")
print("Invalid wait times:", appointments["invalid_wait_time"].sum())
print("Invalid consultation times:",
      appointments["invalid_consultation_time"].sum())

print("\nSATISFACTION VALIDATION")
print("Missing feedback comments:",
      satisfaction["feedback_missing"].sum())

print("\nRESOURCE VALIDATION")
print("Bed violations:", resources["bed_violation"].sum())
print("ICU violations:", resources["icu_violation"].sum())
print("Surgery violations:", resources["surgery_violation"].sum())
print("Records with any anomaly:",
      resources["any_resource_anomaly"].sum())

print("\nProcessed datasets saved successfully!")
