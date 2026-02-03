# Analysis Plan

## Study Objective
To investigate the distribution of the Psychological Burden Index (PBI) and its association with demographic and socioeconomic factors in the U.S. population.

## Phase 1: Data Preprocessing and Index Construction
1.  Merge relevant NHANES 2017-2018 (J) cycle datasets: `DEMO_J`, `DPQ_J`, `HSQ_J`, `SLQ_J`, `DLQ_J`, `FSQ_J`, and `BMX_J`.
2.  Recode variables:
    *   Reverse code `HSD010`.
    *   Calculate absolute deviation of `SLD012` from 7.5.
    *   Binary recode `DLQ040` (Burden vs. No Burden).
3.  Apply outlier screening (|z| > 4) and exclude levels with <5% membership.
4.  Standardize components and compute the Psychological Burden Index (PBI).
5.  Generate the STROBE flow diagram.

## Phase 2: Descriptive Statistics
1.  Calculate weighted means, standard errors, and confidence intervals for the PBI and its individual components.
2.  Examine PBI distribution across key demographic strata (Age, Gender, Race/Ethnicity, Income-to-Poverty Ratio).

## Phase 3: Primary Analysis
1.  **Multiple Linear Regression:** Estimate the association between socioeconomic predictors and the PBI, adjusting for age and gender.
2.  **Subgroup Analysis:** Test for interactions between geographic proxies (PSU/Strata) and socioeconomic status on PBI levels.

## Phase 4: Sensitivity Analysis
1.  Re-run the primary models using different weights (e.g., `WTINT2YR`) to ensure robustness.
2.  Assess the impact of alternative cognitive proxies (e.g., using only specific PHQ-9 items related to concentration).

## Statistical Software
All analyses will be conducted using Python's `statsmodels` or specialized survey analysis libraries that support NHANES complex design (e.g., `survey` package equivalents in Python).
