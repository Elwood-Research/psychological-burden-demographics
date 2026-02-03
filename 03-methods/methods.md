# Statistical Methods

## Psychological Burden Index (PBI) Construction
The Psychological Burden Index (PBI) is a composite measure designed to quantify the multi-dimensional nature of psychological and physiological stress. The index is constructed by combining the following six components:

1.  **Depressive Symptoms (PHQ-9):** A total score derived from the Patient Health Questionnaire (DPQ010-DPQ090), ranging from 0 to 27.
2.  **General Health (HSD010):** Self-reported general health condition, reverse-coded so that higher values indicate poorer health (1 = Excellent to 5 = Poor).
3.  **Sleep Duration (SLD012):** Self-reported number of hours of sleep on weekdays or workdays. For index integration, this is transformed into the absolute deviation from the recommended 7.5 hours.
4.  **Cognitive Function Proxy:** In the 2017-2018 (J) cycle, where performance-based cognitive tests (e.g., CERAD, Digit Symbol Substitution) were not administered, we use self-reported cognitive difficulty (DLQ040: "serious difficulty concentrating, remembering, or making decisions") as the best available proxy.
5.  **Food Security (FSDHH):** Household food security status (1 = Food Secure to 4 = Very Low Food Security).
6.  **Body Mass Index (BMXBMI):** Measured BMI in kg/m².

### Combination Method
Each continuous component (PHQ-9, BMI, Sleep Deviation) is standardized using Z-score transformation. Categorical components (Cognitive Difficulty, Food Security) are assigned weighted scores or standardized based on their distribution. The PBI is calculated as the arithmetic sum of these standardized components, where higher scores represent a greater psychological and physiological burden.

## Outlier Screening and Data Cleaning
Continuous variables are screened for extreme outliers. Observations with a Z-score absolute value greater than 4 (|z| > 4) for any continuous variable (PHQ-9, SLD012, BMXBMI) are considered biologically or statistically implausible and are removed from the analytic sample prior to modeling.

For categorical variables, levels with less than 5% membership in the sample are excluded or collapsed into adjacent categories to ensure statistical stability and protect against small-cell bias.

## Survey Design and National Representation
To ensure results are representative of the non-institutionalized U.S. civilian population, all analyses incorporate the complex survey design of NHANES:

*   **Sample Weights:** The `WTMEC2YR` weights are used to account for the unequal probability of selection, non-response, and oversampling of certain demographic groups.
*   **Variance Estimation:** Geography-based variance estimation is performed using the masked variance units:
    *   **Strata:** `SDMVSTRA`
    *   **Primary Sampling Units (PSU):** `SDMVPSU`
*   This approach accounts for the multi-stage, clustered probability sampling design, even in the absence of State or FIPS identifiers in public-use data.

## Reporting Standards
A STROBE (Strengthening the Reporting of Observational Studies in Epidemiology) flow diagram will be constructed to detail the selection process, including all exclusions and the final analytic sample size.
