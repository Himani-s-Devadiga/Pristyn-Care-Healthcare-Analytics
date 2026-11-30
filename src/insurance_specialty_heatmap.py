import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("reports/insurance_specialty_analysis.csv")

pivot = df.pivot(
    index="insurance_type",
    columns="specialty",
    values="no_show_rate_pct"
)

plt.figure(figsize=(13, 6))

sns.heatmap(
    pivot,
    annot=True,
    fmt=".1f",
    cmap="YlOrRd",
    linewidths=0.5
)

plt.title("No-Show Rate: Insurance Type vs Specialty")
plt.xlabel("Specialty")
plt.ylabel("Insurance Type")

plt.tight_layout()

plt.savefig(
    "visualizations/insurance_specialty_heatmap.png",
    dpi=300
)

plt.show()

print("Heatmap saved successfully.")