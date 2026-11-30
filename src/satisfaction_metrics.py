
import pandas as pd
from pathlib import Path

df = pd.read_csv(
    "data/processed/satisfaction_validated.csv"
)

print("=" * 55)
print("PATIENT SATISFACTION ANALYSIS")
print("=" * 55)

# Overall satisfaction
print("\nOVERALL SATISFACTION")
print("Total survey responses:", len(df))

print(
    "Average overall satisfaction:",
    round(df["overall_satisfaction"].mean(), 2), "/ 5"
)

# Average ratings
rating_columns = [
    "doctor_rating",
    "nurse_rating",
    "cleanliness_rating",
    "billing_clarity_rating"
]

print("\nAVERAGE CATEGORY RATINGS")

for column in rating_columns:
    print(
        column,
        ":",
        round(df[column].mean(), 2), "/ 5"
    )

# Recommendation analysis
print("\nWOULD RECOMMEND")
print(df["would_recommend"].value_counts())

recommendation_pct = (
    df["would_recommend"].value_counts(normalize=True) * 100
)

print("\nRECOMMENDATION PERCENTAGES")
print(recommendation_pct.round(2))

# Department-wise satisfaction
department_satisfaction = df.groupby("department").agg(
    responses=("survey_id", "count"),
    average_satisfaction=("overall_satisfaction", "mean")
).reset_index()

department_satisfaction["average_satisfaction"] = (
    department_satisfaction["average_satisfaction"].round(2)
)

print("\nDEPARTMENT-WISE SATISFACTION")
print(department_satisfaction.to_string(index=False))

# Save results
Path("reports").mkdir(exist_ok=True)

department_satisfaction.to_csv(
    "reports/department_satisfaction_metrics.csv",
    index=False
)

print("\nSatisfaction metrics saved successfully!")
