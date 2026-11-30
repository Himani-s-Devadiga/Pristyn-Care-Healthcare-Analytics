
import pandas as pd
from pathlib import Path

resources = pd.read_csv(
    "data/processed/resources_validated.csv"
)

report = pd.DataFrame([
    {
        "Issue": "Occupied beds exceed total beds",
        "Affected Records": int(resources["bed_violation"].sum()),
        "Recommended Action": "Verify bed capacity and occupancy with source records."
    },
    {
        "Issue": "ICU occupancy exceeds ICU capacity",
        "Affected Records": int(resources["icu_violation"].sum()),
        "Recommended Action": "Verify ICU bed counts and occupancy."
    },
    {
        "Issue": "Completed surgeries exceed scheduled surgeries",
        "Affected Records": int(resources["surgery_violation"].sum()),
        "Recommended Action": "Check scheduling, completion counts and reporting periods."
    },
    {
        "Issue": "Missing patient feedback comments",
        "Affected Records": 163,
        "Recommended Action": "Retain as missing; investigate survey collection completeness."
    }
])

output = Path("reports/data_remediation_plan.csv")
report.to_csv(output, index=False)

print(report.to_string(index=False))
print("\nRemediation report saved:", output)
