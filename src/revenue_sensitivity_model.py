
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Illustrative assumptions only — not actual Pristyn Care business data.
assumptions = {
    "Monthly enquiries": 1000,
    "Baseline conversion rate": 0.10,
    "Average revenue per converted patient (INR)": 50000,
    "Target conversion lift": 0.05,
}

# Revenue sensitivity at different conversion lifts.
lifts = [0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.07, 0.08, 0.09, 0.10]

rows = []

for lift in lifts:
    baseline_patients = (
        assumptions["Monthly enquiries"]
        * assumptions["Baseline conversion rate"]
    )

    improved_conversion = (
        assumptions["Baseline conversion rate"] + lift
    )

    improved_patients = (
        assumptions["Monthly enquiries"] * improved_conversion
    )

    additional_patients = improved_patients - baseline_patients

    additional_revenue = (
        additional_patients
        * assumptions["Average revenue per converted patient (INR)"]
    )

    rows.append({
        "Conversion Lift (percentage points)": lift,
        "Improved Conversion Rate": improved_conversion,
        "Additional Converted Patients": additional_patients,
        "Illustrative Additional Monthly Revenue (INR)": additional_revenue,
    })

sensitivity_df = pd.DataFrame(rows)

assumptions_df = pd.DataFrame({
    "Assumption": list(assumptions.keys()),
    "Illustrative Value": list(assumptions.values()),
    "Explanation": [
        "Hypothetical monthly enquiry volume",
        "Hypothetical baseline enquiry-to-patient conversion rate",
        "Hypothetical average revenue per converted patient",
        "Target lift requested in the project brief; treated as percentage-point increase"
    ]
})

output_path = "reports/revenue_sensitivity_model.xlsx"

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    assumptions_df.to_excel(
        writer, sheet_name="Assumptions", index=False
    )
    sensitivity_df.to_excel(
        writer, sheet_name="Sensitivity Analysis", index=False
    )

# Format workbook.
workbook = load_workbook(output_path)

for sheet in workbook.worksheets:
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="1F4E78",
            end_color="1F4E78",
            fill_type="solid"
        )
        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    for column in sheet.columns:
        max_length = max(
            len(str(cell.value or "")) for cell in column
        )
        sheet.column_dimensions[
            get_column_letter(column[0].column)
        ].width = min(max_length + 3, 55)

# Percentage formatting.
sensitivity_sheet = workbook["Sensitivity Analysis"]

for row in range(2, sensitivity_sheet.max_row + 1):
    sensitivity_sheet.cell(row, 1).number_format = "0%"
    sensitivity_sheet.cell(row, 2).number_format = "0.0%"
    sensitivity_sheet.cell(row, 4).number_format = '"₹"#,##0'

assumptions_sheet = workbook["Assumptions"]

assumptions_sheet["B3"].number_format = "0%"
assumptions_sheet["B5"].number_format = "0%"

workbook.save(output_path)

print("REVENUE SENSITIVITY MODEL CREATED")
print("File:", output_path)
print("\nIllustrative sensitivity analysis:")
print(sensitivity_df.to_string(index=False))
print("\nImportant: All inputs are hypothetical, not actual business figures.")
