# Requirements: Psychological Burden Study

## Datasets
- `DEMO_J`: Demographics and weights.
- `DPQ_J`: Depression screener (PHQ-9).
- `HSQ_J`: General health status.
- `SLQ_J`: Sleep disorders/hours.
- `FSQ_J`: Food security.
- `BMX_J`: Body measurements (BMI).
- `DR1TOT_J`: Dietary intake (Nutritional factors).

## Variables
### Index Components (PBI)
1. **Depression**: PHQ-9 Total Score (`DPQ010` to `DPQ090`).
2. **Physical Health**: General health condition (`HSD010`).
3. **Poor Sleep**: Trouble sleeping (`DPQ030`) and sleep hours (`SLD012`).
4. **Cognition**: Trouble concentrating (`DPQ070`).
5. **Resources**: Food security status (`FSDHH`).
6. **Nutritional Factors**: BMI (`BMXBMI`) and Energy intake (`DR1TKCAL`).

### Demographic/Analysis Variables
- Age (`RIDAGEYR`)
- Gender (`RIAGENDR`)
- Race/Ethnicity (`RIDRETH3`)
- Income/Poverty Ratio (`INDFMPIR`)
- Weights (`WTMEC2YR`, `SDMVPSU`, `SDMVSTRA`)

## Geography
- Note: Specific State and FIPS codes are not available in public NHANES data. Analysis will use demographic strata as a proxy for population diversity.
