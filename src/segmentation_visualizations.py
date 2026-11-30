
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

df = pd.read_csv("data/raw/da_healthcare_appointments.csv")

output_dir = Path("visualizations")
output_dir.mkdir(parents=True, exist_ok=True)

segments = [
    "department",
    "insurance_type",
    "patient_age_group"
]

for column in segments:
    summary = (
        df.groupby(column)
        .agg(
            total_appointments=("appointment_id", "count"),
            no_show_appointments=("no_show", "sum")
        )
    )

    summary["no_show_rate_pct"] = (
        summary["no_show_appointments"]
        / summary["total_appointments"] * 100
    )

    summary = summary.sort_values("no_show_rate_pct")

    plt.figure(figsize=(10, 6))

    bars = plt.barh(
        summary.index.astype(str),
        summary["no_show_rate_pct"]
    )

    plt.title(f"Appointment No-Show Rate by {column.replace('_', ' ').title()}")
    plt.xlabel("No-Show Rate (%)")
    plt.ylabel(column.replace("_", " ").title())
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

    plt.tight_layout()

    output_path = output_dir / f"no_show_by_{column}.png"
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print("Saved:", output_path)

print("\nAll segmentation visualizations generated.")
