\# Executive Brief

\## Pristyn Care Healthcare Analytics

\*\*Week 6 – Deep-Dive Analysis\*\*



\### 1. Business Objective



The objective of this analysis is to understand appointment no-shows, identify important patient and appointment segments, evaluate potential predictors and recommend experiments to improve appointment attendance.



The analysis uses 2,000 appointment records, supported by patient satisfaction and resource utilisation datasets.



\### 2. Key Findings



\*\*Overall appointment performance\*\*



\- Total appointments: 2,000

\- Attended appointments: 1,676

\- No-show appointments: 324

\- Overall no-show rate: \*\*16.20%\*\*

\- Average waiting time: 35.23 minutes



\*\*Specialty segmentation\*\*



| Specialty | No-show rate |

|---|---:|

| General Medicine | 22.50% |

| Dermatology | 20.46% |

| Ophthalmology | 19.93% |

| Cardiology | 9.49% |



Specialty was statistically associated with no-show status (chi-square = 32.6104, p = 0.000031). However, Cramér's V = 0.1277 indicates a weak association.



Department, insurance type and age group did not show statistically significant associations in the tests performed.



\*\*Appointment behaviour\*\*



\- Lead time did not show a significant association with no-shows (p = 0.8099).

\- Appointment hour did not show a significant association (p = 0.4353).

\- Appointment weekday did not show a significant association (p = 0.1935).

\- Waiting-time differences between attended and missed appointments were not statistically significant (p = 0.5362).



These results suggest that the observed differences should be investigated further rather than treated as established causes.



\### 3. Predictive Modelling



A logistic regression model was developed using specialty, department, insurance type, patient age group and booking hour.



| Evaluation metric | Result |

|---|---:|

| Accuracy | 55.50% |

| Precision | 20.11% |

| Recall | 58.46% |

| F1 score | 29.92% |

| ROC-AUC | 0.585 |



Class balancing improved the model's ability to identify no-show appointments. However, its low ROC-AUC and high number of false positives indicate that it is not ready for operational deployment.



Further feature engineering, model comparison and validation are recommended.



\### 4. Business Recommendations



1\. Review appointment workflows in General Medicine, Dermatology and Ophthalmology, which recorded the highest observed no-show rates.

2\. Evaluate appointment reminders at different times before scheduled appointments.

3\. Test SMS and WhatsApp reminder effectiveness through controlled experiments.

4\. Introduce appointment confirmation, cancellation and rescheduling options.

5\. Monitor specialty-wise attendance and confirmation rates regularly.

6\. Improve predictive modelling before considering operational use.



\### 5. Proposed Experiments



Four A/B tests have been proposed:



\- Reminder timing: 48-hour reminder versus 24-hour and 2-hour reminders.

\- Communication channel: SMS versus WhatsApp.

\- Specialty-specific messaging versus standard reminders.

\- Interactive confirmation and rescheduling versus standard notifications.



These are proposed experiments. Their effectiveness must be measured using controlled tests.



\### 6. Revenue and Funnel Analysis Limitation



The project brief requests analysis of a seven-stage patient acquisition funnel and the revenue impact of a 5% conversion lift.



The supplied datasets do not contain the required stage-level patient journey records or actual revenue information. Therefore, actual funnel drop-off percentages, leakage points and revenue impact cannot be established.



An Excel sensitivity model has been prepared using explicitly hypothetical inputs. At a hypothetical 5-percentage-point conversion increase, it estimates 50 additional converted patients and ₹25,00,000 in additional monthly revenue. This is an illustrative scenario, not an observed business result.



Actual calculations require stage-level conversion counts, patient journey identifiers and revenue or contribution-margin data.



\### 7. Conclusion



The analysis identifies specialty as a statistically significant but weakly associated factor in appointment no-shows. Other tested appointment and patient characteristics did not demonstrate statistically significant relationships.



The proposed experiments provide practical opportunities to evaluate attendance improvement strategies. Predictive modelling requires further improvement before operational use.



The next priority is to obtain complete patient acquisition funnel and revenue data to support the remaining business requirements with measured results.

