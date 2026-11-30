\# Predictive Modelling Methodology

\## Pristyn Care Healthcare Analytics



\### 1. Objective

Develop an exploratory machine learning model to identify appointment no-show risk using available appointment information.



\### 2. Dataset

\- Source: da\_healthcare\_appointments.csv

\- Total records: 2,000

\- Target variable: no\_show

\- Attended appointments: 1,676

\- No-show appointments: 324

\- No-show rate: 16.20%



\### 3. Selected Features

\- Specialty

\- Department

\- Insurance type

\- Patient age group

\- Booking hour



Post-appointment variables such as consultation duration were excluded to prevent information leakage.



\### 4. Data Preprocessing

\- Categorical variables were imputed using the most frequent category.

\- One-hot encoding was applied to categorical variables.

\- Booking hour was imputed using the median and standardised.

\- The dataset was divided into 80% training and 20% testing data.

\- Stratified sampling preserved the target-class proportions.



\### 5. Model

Algorithm: Logistic Regression



Class imbalance was addressed using:

class\_weight = balanced



\### 6. Model Evaluation



| Metric | Result |

|---|---:|

| Accuracy | 55.50% |

| Precision | 20.11% |

| Recall | 58.46% |

| F1 Score | 29.92% |

| ROC-AUC | 0.585 |



\### 7. Confusion Matrix



| | Predicted Attended | Predicted No-show |

|---|---:|---:|

| Actual Attended | 184 | 151 |

| Actual No-show | 27 | 38 |



The model identified 38 out of 65 actual no-show appointments in the test dataset.



\### 8. Feature Analysis



The strongest positive model coefficients included:

\- General Medicine

\- Dermatology

\- Patient age group 0–18

\- Ophthalmology



The strongest negative coefficients included:

\- Cardiology

\- Gynecology

\- Patient age group 51–65

\- Orthopedics



These represent associations relative to reference categories, not causal relationships.



\### 9. Limitations

\- ROC-AUC of 0.585 indicates weak predictive discrimination.

\- Precision of 20.11% indicates a high false-positive rate.

\- The model is exploratory and not suitable for direct operational deployment.

\- Results are based on the supplied dataset and may not generalise to real-world patient populations.

\- Further feature engineering, validation and model comparison are required.



\### 10. Conclusion

Class balancing improved no-show recall from 0% to 58.46%, but overall predictive performance remains limited. Specialty and age-group categories showed some predictive associations. The model provides an initial analytical baseline for further investigation rather than a reliable production prediction system.ss

