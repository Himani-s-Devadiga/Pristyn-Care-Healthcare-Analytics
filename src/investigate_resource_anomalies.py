
import pandas as pd

df = pd.read_csv("data/raw/sunrise_resource_utilisation.csv")

checks = {
    "Occupied beds above capacity":
        df[df["occupied_beds"] > df["total_beds"]],

    "ICU occupancy above capacity":
        df[df["icu_beds_occupied"] > df["icu_beds_total"]],

    "Completed surgeries above scheduled":
        df[df["surgeries_completed"] > df["surgeries_scheduled"]]
}

for title, result in checks.items():
    print("\n" + "=" * 65)
    print(title)
    print("Number of records:", len(result))
    print("=" * 65)

    print(result.head(10).to_string(index=False))

print("\n========== RESOURCE SUMMARY ==========")
print(df.describe().round(2).to_string())
