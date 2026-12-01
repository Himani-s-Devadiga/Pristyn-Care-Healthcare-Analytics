\# PRISTYN CARE

\## Healthcare Analytics — Strategic Brief



\*\*Project:\*\* Pristyn Care Healthcare Analytics  

\*\*Deliverable:\*\* Week 12 — Final Dashboard and Strategic Brief  

\*\*Analysis scope:\*\* Healthcare appointments, patient satisfaction and resource utilisation



\---



\## 1. Situation



This project analyses healthcare appointment performance to understand patient no-shows, waiting times, patient satisfaction and hospital resource utilisation.



The analysis uses 2,000 healthcare appointment records, supported by patient satisfaction and resource utilisation datasets. The primary objective is to identify operational patterns, evaluate potential factors associated with missed appointments and recommend practical improvements.



The baseline analysis recorded 324 no-show appointments out of 2,000, resulting in an overall no-show rate of 16.20%. Average patient waiting time was 35.23 minutes.



\## 2. Key Findings



\*\*Appointment attendance:\*\* The overall no-show rate was 16.20%, indicating an opportunity to investigate appointment confirmation and reminder processes.



\*\*Specialty-level differences:\*\* General Medicine recorded a 22.50% no-show rate, Dermatology 20.46% and Ophthalmology 19.93%. Specialty had a statistically significant association with no-show status (p = 0.000031), but the effect size was weak (Cramér's V = 0.1277).



\*\*Other appointment factors:\*\* Department, insurance type, age group, booking lead time, appointment hour and weekday did not demonstrate statistically significant associations with no-show status in the tests performed.



\*\*Patient waiting experience:\*\* Average waiting time was 35.23 minutes. The difference between attended and missed appointments was not statistically significant.



\*\*Predictive modelling:\*\* The exploratory Logistic Regression model achieved a ROC-AUC of 0.585, recall of 58.46% and precision of 20.11%. Its predictive performance is insufficient for operational deployment.



\*\*Data limitations:\*\* The supplied datasets do not contain complete seven-stage acquisition funnel records or actual revenue information. Resource utilisation data also contains anomalies requiring further validation.



\## 3. Business Implications



The observed specialty-level differences justify further investigation of appointment workflows in higher no-show specialties. However, the weak association means specialty should not be treated as a standalone explanation for missed appointments.



The average waiting time highlights the importance of monitoring patient flow and departmental operations. Since the available analysis does not establish a statistically significant relationship between waiting time and no-shows, operational improvements should be evaluated independently through appropriate performance measures.



The predictive model should remain exploratory. Automated patient-level decisions should not be based on its current predictions.



Incomplete funnel and revenue data limits the ability to quantify acquisition-stage losses and actual financial benefits. Better data collection is required for future business-impact measurement.



\## 4. Prioritised Recommendations



\### Priority 1 — Improve Appointment Attendance



\*\*Recommended actions:\*\*

\- Review appointment confirmation workflows in General Medicine, Dermatology and Ophthalmology.

\- Test SMS and WhatsApp reminder communication.

\- Compare reminder timings such as 48 hours, 24 hours and 2 hours before appointments.

\- Provide convenient appointment confirmation, cancellation and rescheduling options.



\*\*Expected impact:\*\* Better visibility into patient confirmation behaviour and the opportunity to reduce missed appointments if tested interventions prove effective.



\*\*KPIs to monitor:\*\* No-show rate, confirmation rate, cancellation rate and rescheduling rate.



\### Priority 2 — Improve Patient Waiting Experience



\*\*Recommended actions:\*\*

\- Monitor average waiting time by department.

\- Identify departments and time periods with consistently longer waits.

\- Review appointment scheduling and patient-flow processes.

\- Track patient satisfaction alongside waiting-time performance.



\*\*Expected impact:\*\* Improved visibility into operational bottlenecks and opportunities to improve the patient experience.



\*\*KPIs to monitor:\*\* Average waiting time, waiting-time distribution and average patient satisfaction score.



\### Priority 3 — Strengthen Resource Monitoring and Data Quality



\*\*Recommended actions:\*\*

\- Validate hospital and ICU bed utilisation records.

\- Investigate anomalous resource observations.

\- Establish consistent resource reporting procedures.

\- Improve the availability of patient journey and revenue data for future analysis.



\*\*Expected impact:\*\* More reliable operational reporting and better-informed resource planning decisions.



\*\*KPIs to monitor:\*\* Bed occupancy, ICU occupancy, resource data completeness and anomaly rate.



\## 5. Conclusion



The analysis establishes a baseline for appointment attendance, waiting time and patient satisfaction. Specialty was statistically associated with no-show status, although the relationship was weak. Other tested factors did not demonstrate statistically significant associations.



The recommended priorities are to experiment with appointment attendance interventions, improve monitoring of patient waiting experience and strengthen resource data quality.



All proposed improvements should be evaluated using measurable KPIs and controlled experiments. Further data collection and predictive model validation are necessary before making stronger operational or financial claims.



\*\*Note:\*\* Expected impacts in this brief are proposed outcomes, not measured improvements or guaranteed financial returns.

