
import pandas as pd
from scipy.stats import chi2_contingency
from pathlib import Path

# Load appointment dataset
df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

segments = [
    "department",
    "specialty",
    "insurance_type",
    "patient_age_group"
]

results = []

for column in segments:
    contingency_table = pd.crosstab(df[column], df["no_show"])

    chi2, p_value, dof, expected = chi2_contingency(
        contingency_table
    )

    results.append({
        "Variable": column,
        "Chi_square": round(chi2, 4),
        "Degrees_of_freedom": dof,
        "P_value": round(p_value, 6),
        "Significant_at_0.05": p_value < 0.05
    })

results_df = pd.DataFrame(results)

output_path = Path("reports/statistical_test_results.csv")
results_df.to_csv(output_path, index=False)

print("CHI-SQUARE STATISTICAL TEST RESULTS")
print(results_df.to_string(index=False))

print("\nInterpretation:")
for _, row in results_df.iterrows():
    if row["Significant_at_0.05"]:
        print(f"{row['Variable']}: Significant association with no-show status.")
    else:
        print(f"{row['Variable']}: No statistically significant association detected.")

print(f"\nResults saved to: {output_path}")
