
import pandas as pd

df = pd.read_csv("data/raw/sunrise_resource_utilisation.csv")

df["bed_violation"] = df["occupied_beds"] > df["total_beds"]

df["icu_violation"] = (
    df["icu_beds_occupied"] > df["icu_beds_total"]
)

df["surgery_violation"] = (
    df["surgeries_completed"] > df["surgeries_scheduled"]
)

print("========== ANOMALY OVERLAP ==========")

print("\nRecords violating each rule:")
print(df[["bed_violation", "icu_violation", "surgery_violation"]].sum())

print("\nRecords with at least one violation:")
print(
    df[["bed_violation", "icu_violation", "surgery_violation"]]
    .any(axis=1).sum()
)

print("\nRecords violating all three rules:")
print(
    df[["bed_violation", "icu_violation", "surgery_violation"]]
    .all(axis=1).sum()
)

print("\nOverlap combinations:")
print(
    df.groupby(
        ["bed_violation", "icu_violation", "surgery_violation"]
    ).size()
)

print("\nSample records with all three violations:")
print(
    df[df[["bed_violation", "icu_violation", "surgery_violation"]]
       .all(axis=1)][
        ["record_id", "hospital", "department", "date",
         "total_beds", "occupied_beds",
         "icu_beds_total", "icu_beds_occupied",
         "surgeries_scheduled", "surgeries_completed"]
    ].head(10).to_string(index=False)
)
