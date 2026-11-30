
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

# Calculate no-show rate by specialty
summary = (
    df.groupby("specialty")
    .agg(
        total_appointments=("appointment_id", "count"),
        no_show_appointments=("no_show", "sum")
    )
)

summary["no_show_rate_pct"] = (
    summary["no_show_appointments"]
    / summary["total_appointments"] * 100
)

summary = summary.sort_values("no_show_rate_pct", ascending=True)

# Create output folder
output_dir = Path("visualizations")
output_dir.mkdir(parents=True, exist_ok=True)

# Plot
plt.figure(figsize=(10, 6))

bars = plt.barh(
    summary.index,
    summary["no_show_rate_pct"]
)

plt.title("Appointment No-Show Rate by Specialty")
plt.xlabel("No-Show Rate (%)")
plt.ylabel("Medical Specialty")
plt.grid(axis="x", linestyle="--", alpha=0.4)

plt.xlim(0, summary["no_show_rate_pct"].max() + 3)

for bar in bars:
    width = bar.get_width()
    plt.text(
        width + 0.2,
        bar.get_y() + bar.get_height() / 2,
        f"{width:.2f}%",
        va="center"
    )