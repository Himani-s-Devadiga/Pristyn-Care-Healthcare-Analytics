
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("reports/lead_time_analysis.csv")

plt.figure(figsize=(9, 5))

bars = plt.bar(
    df["lead_time_group"].astype(str),
    df["no_show_rate_pct"]
)

plt.title("Appointment No-Show Rate by Booking Lead Time")
plt.xlabel("Booking Lead Time")
plt.ylabel("No-Show Rate (%)")
plt.ylim(0, df["no_show_rate_pct"].max() + 3)
plt.grid(axis="y", linestyle="--", alpha=0.4)

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 0.2,
        f"{height:.2f}%",
        ha="center"
    )

plt.tight_layout()

output_path = Path("visualizations/no_show_by_lead_time.png")
plt.savefig(output_path, dpi=300, bbox_inches="tight")
plt.close()

print("Visualization saved to:", output_path)
