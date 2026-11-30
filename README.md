# Pristyn Care Healthcare Analytics

## Project Overview

Healthcare analytics project developed as part of the Cynaris Data Analyst Internship.

The project focuses on data validation, data quality assessment, baseline KPI analysis, and SQL-based appointment analysis.

## Datasets

- Healthcare appointments: 2,000 records
- Patient satisfaction: 600 records
- Resource utilisation: 400 records

## Technology Stack

- Python
- Pandas
- SQLite
- SQL
- NumPy
- Matplotlib
- Seaborn
- Excel

## Project Structure

```text
Pristyn-Care-Healthcare-Analytics/
├── data/
│   ├── raw/
│   ├── processed/
│   └── healthcare_analytics.db
├── notebooks/
├── reports/
├── sql/
├── src/
└── visualizations/
```

## Work Completed

### Data Quality

- Dataset inventory and quality assessment
- Missing-value and duplicate checks
- Resource utilisation anomaly detection
- Data remediation plan
- Validated datasets

### Python Analysis

- Appointment baseline metrics
- Patient satisfaction metrics
- Resource utilisation metrics
- Consolidated KPI report

### SQL Analysis

- SQLite database creation
- Appointment-level SQL queries
- Department-wise no-show analysis
- Waiting and consultation time analysis
- SQL results exported to CSV

## Key Baseline Findings

- Total appointments: 2,000
- No-show appointments: 324
- No-show rate: 16.20%
- Average waiting time: 35.23 minutes
- Average consultation time: 21.23 minutes
- Average patient satisfaction: 3.04/5

Emergency recorded the highest department-level no-show rate at 18%.

## Data Limitations

The supplied datasets do not contain the complete seven-stage marketing-to-surgery funnel or revenue information. Actual funnel conversion and revenue impact therefore cannot yet be calculated.

Resource utilisation records contain data inconsistencies. These records are flagged rather than silently corrected.

## How to Run

### 1. Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn openpyxl sqlalchemy scipy
```

### 2. Run Data Validation

```bash
python src/data_pipeline.py
```

### 3. Generate Baseline Metrics

```bash
python src/baseline_metrics.py
```

### 4. Create SQLite Database

```bash
python src/load_sqlite.py
```

### 5. Run SQL Analysis

```bash
python src/run_sql_analysis.py
```

### 6. Export SQL Results

```bash
python src/export_sql_results.py
```
