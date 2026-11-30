import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("reports/appointment_hour_analysis.csv")

plt.figure(figsize=(10, 5))

plt.bar(
    df["appointment_hour"].astype(str),
    df["no_show_rate_pct"]
)

plt.title("No-Show Rate by Appointment Hour")
plt.xlabel("Appointment Hour")
plt.ylabel("No-Show Rate (%)")

plt.ylim(0, df["no_show_rate_pct"].max() + 4)
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()
plt.savefig(
    "visualizations/no_show_by_appointment_hour.png",
    dpi=300
)

plt.show()

print("Visualization saved successfully.")