import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["appointment_date"] = pd.to_datetime(df["appointment_date"])
df["appointment_weekday"] = df["appointment_date"].dt.day_name()

table = pd.crosstab(
    df["appointment_weekday"],
    df["no_show"]
)

chi2, p_value, dof, expected = chi2_contingency(table)

print("APPOINTMENT WEEKDAY CHI-SQUARE TEST")
print("\nContingency table:")
print(table)

print("\nChi-square statistic:", round(chi2, 4))
print("Degrees of freedom:", dof)
print("P-value:", round(p_value, 6))

if p_value < 0.05:
    print("Result: Significant association detected.")
else:
    print("Result: No statistically significant association detected.")