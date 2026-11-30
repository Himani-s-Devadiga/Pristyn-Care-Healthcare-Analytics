import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

attended = df.loc[df["no_show"] == 0, "wait_time_mins"]
no_show = df.loc[df["no_show"] == 1, "wait_time_mins"]

t_stat, p_value = ttest_ind(
    attended,
    no_show,
    equal_var=False
)

print("WAITING TIME INDEPENDENT T-TEST")
print("Attended average:", round(attended.mean(), 2))
print("No-show average:", round(no_show.mean(), 2))
print("T-statistic:", round(t_stat, 4))
print("P-value:", round(p_value, 6))

if p_value < 0.05:
    print("Result: Significant difference detected.")
else:
    print("Result: No statistically significant difference detected.")