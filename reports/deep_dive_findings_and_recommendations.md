\# Deep-Dive Findings and Recommendations

\## Pristyn Care Healthcare Analytics



\### 1. Executive Summary



This analysis examines appointment no-shows using 2,000 healthcare appointment records. The investigation includes segmentation, statistical testing, lead-time analysis, appointment timing, waiting-time analysis and exploratory predictive modelling.



The overall appointment no-show rate is \*\*16.20%\*\* (324 out of 2,000 appointments).



Specialty showed a statistically significant association with no-show status, although its effect size was weak. Other tested factors did not show statistically significant associations.



The logistic regression model achieved 58.46% recall after class balancing, but its ROC-AUC was only 0.585. It is therefore not suitable for operational deployment in its current form.



\### 2. Overall Baseline



| Metric | Result |

|---|---:|

| Total appointments | 2,000 |

| Attended appointments | 1,676 |

| No-show appointments | 324 |

| Overall no-show rate | 16.20% |

| Average waiting time | 35.23 minutes |

| Average consultation time | 21.23 minutes |



\### 3. Segmentation Findings



\#### 3.1 Department-wise No-show Rates



| Department | No-show rate |

|---|---:|

| Emergency | 18.00% |

| Wellness Center | 16.20% |

| Specialist Clinic | 15.57% |

| OPD | 14.75% |



The department-level differences were not statistically significant (chi-square p = 0.5451).



\#### 3.2 Specialty-wise No-show Rates



| Specialty | No-show rate |

|---|---:|

| General Medicine | 22.50% |

| Dermatology | 20.46% |

| Ophthalmology | 19.93% |

| ENT | 17.72% |

| Pediatrics | 16.89% |

| Orthopedics | 12.60% |

| Gynecology | 9.50% |

| Cardiology | 9.49% |



Specialty had a statistically significant association with no-show status (chi-square = 32.6104, p = 0.000031).



Cramér's V was 0.1277, indicating a weak association. General Medicine, Dermatology and Ophthalmology had the highest observed no-show rates.



\#### 3.3 Insurance-wise No-show Rates



| Insurance type | No-show rate |

|---|---:|

| Self-pay | 17.72% |

| Government | 15.85% |

| Private | 15.73% |

| Corporate | 15.46% |



The association between insurance type and no-show status was not statistically significant (p = 0.7570).



\#### 3.4 Age-group No-show Rates



| Age group | No-show rate |

|---|---:|

| 0–18 | 19.16% |

| 19–35 | 18.21% |

| 36–50 | 14.46% |

| 51–65 | 13.22% |

| 65+ | 15.89% |



The age-group association was not statistically significant (p = 0.1140).



\### 4. Lead-time Analysis



| Booking lead time | Appointments | No-show rate |

|---|---:|---:|

| 1–3 days | 442 | 14.71% |

| 4–7 days | 573 | 16.75% |

| 8–10 days | 394 | 16.75% |

| 11–14 days | 591 | 16.41% |



The average booking lead time was approximately 7.5 days.



Chi-square testing found no statistically significant association between lead-time group and no-show status (p = 0.8099).



\### 5. Appointment Timing Analysis



\#### 5.1 Appointment Hour



The highest observed no-show rate was at 10 AM (20.81%), followed by 12 PM (19.52%).



The association between appointment hour and no-show status was not statistically significant (p = 0.4353).



\#### 5.2 Appointment Weekday



| Weekday | No-show rate |

|---|---:|

| Monday | 20.44% |

| Tuesday | 14.86% |

| Wednesday | 11.67% |

| Thursday | 16.61% |

| Friday | 16.84% |

| Saturday | 16.73% |

| Sunday | 15.12% |



The weekday association was not statistically significant (p = 0.1935).



\#### 5.3 Booking Weekday



The booking weekday analysis also showed no statistically significant association with no-show status (p = 0.9457).



\### 6. Waiting-time Analysis



| Appointment status | Average waiting time |

|---|---:|

| Attended | 35.14 minutes |

| No-show | 35.69 minutes |



The difference was not statistically significant (t-test p = 0.5362).



\### 7. Predictive Modelling Findings



A logistic regression model was developed using specialty, department, insurance type, patient age group and booking hour.



Class balancing improved no-show recall.



| Metric | Balanced model |

|---|---:|

| Accuracy | 55.50% |

| Precision | 20.11% |

| Recall | 58.46% |

| F1 score | 29.92% |

| ROC-AUC | 0.585 |



The model correctly identified 38 of 65 no-show appointments in the test dataset but incorrectly flagged 151 attended appointments as potential no-shows.



The model's predictive discrimination is weak and requires further improvement and validation.



\### 8. Key Recommendations



1\. Investigate appointment processes in General Medicine, Dermatology and Ophthalmology, where observed no-show rates were higher.

2\. Examine whether appointment confirmation and reminder processes are consistently applied across specialties.

3\. Monitor appointment attendance by age group to identify whether additional patient communication approaches are useful.

4\. Continue monitoring appointment lead time and appointment-hour patterns, but do not treat the observed differences as statistically established effects.

5\. Improve predictive modelling through feature engineering, model comparison and validation on additional data.

6\. Avoid using the current logistic regression model for automated patient-level decisions.



\### 9. Data Limitations



The supplied datasets contain appointment, patient satisfaction and resource utilisation information. They do not provide the complete seven-stage patient acquisition funnel or actual revenue information.



Consequently:

\- Actual conversion and drop-off rates across the seven acquisition stages cannot be calculated.

\- The three largest funnel leakage points cannot be statistically identified.

\- Actual revenue impact from a 5% conversion lift cannot be calculated.

\- Revenue sensitivity analysis would require clearly labelled illustrative assumptions.



The findings in this report describe the supplied datasets and should not be interpreted as verified real-world business performance.



\### 10. Conclusion



The analysis identified specialty as the only statistically significant association among the four initial categorical segmentation variables tested. Its effect size was weak.



Lead time, appointment hour, booking weekday, appointment weekday and waiting time did not show statistically significant relationships with no-show status in the tests performed.



The predictive model demonstrated improved recall after class balancing but remains weak overall. Further data collection, validation and experimentation are necessary before operational recommendations can be confirmed.

