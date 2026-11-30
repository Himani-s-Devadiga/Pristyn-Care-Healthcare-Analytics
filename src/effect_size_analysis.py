
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency
from pathlib import Path

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

variables = [
    "department",
    "specialty",
    "insurance_type",
    "patient_age_group"
]

results = []

for column in variables:
    table = pd.crosstab(df[column], df["no_show"])

    chi2, p_value, dof, expected = chi2_contingency(table)

    n = table.to_numpy().sum()
    rows, cols = table.shape

    # Cramer's V
    denominator = n * min(rows - 1, cols - 1)
    cramers_v = np.sqrt(chi2 / denominator) if denominator > 0 else np.nan

    results.append({
        "Variable": column,
        "Chi_square": round(chi2, 4),
        "P_value": round(p_value, 6),
        "Cramers_V": round(cramers_v, 4)
    })

results_df = pd.DataFrame(results)

output_path = Path("reports/effect_size_results.csv")
results_df.to_csv(output_path, index=False)

print("EFFECT SIZE ANALYSIS")
print(results_df.to_string(index=False))

print("\nResults saved to:", output_path)
