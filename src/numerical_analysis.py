import pandas as pd

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["no_show"] = pd.to_numeric(df["no_show"])

# Convert age groups into ordered numeric categories
age_mapping = {
    "0-18": 1,
    "19-35": 2,
    "36-50": 3,
    "51-65": 4,
    "65+": 5
}

df["age_group_numeric"] = df["patient_age_group"].map(age_mapping)

columns = [
    "wait_time_mins",
    "consultation_mins",
    "age_group_numeric",
    "no_show"
]

correlation = df[columns].corr().round(3)

print("NUMERICAL CORRELATION ANALYSIS")
print(correlation)

correlation.to_csv("reports/numerical_correlation.csv")

print("\nReport saved: reports/numerical_correlation.csv")