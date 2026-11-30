
import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

df["booking_date"] = pd.to_datetime(df["booking_date"])
df["appointment_date"] = pd.to_datetime(df["appointment_date"])

df["lead_time_days"] = (
    df["appointment_date"] - df["booking_date"]
).dt.days

df["lead_time_group"] = pd.cut(
    df["lead_time_days"],
    bins=[0, 3, 7, 10, 14],
    labels=["1-3 days", "4-7 days", "8-10 days", "11-14 days"]
)

table = pd.crosstab(df["lead_time_group"], df["no_show"])

chi2, p_value, dof, expected = chi2_contingency(table)

print("LEAD-TIME CHI-SQUARE TEST")
print("\nContingency table:")
print(table)

print("\nChi-square statistic:", round(chi2, 4))
print("Degrees of freedom:", dof)
print("P-value:", round(p_value, 6))

if p_value < 0.05:
    print("Result: Significant association detected.")
else:
    print("Result: No statistically significant association detected.")
