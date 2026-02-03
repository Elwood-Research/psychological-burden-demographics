import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Paths
DATA_DIR = '/data/'
STUDY_DIR = '/study/'
OUTPUT_DIR = os.path.join(STUDY_DIR, '04-analysis/outputs/')
TABLES_DIR = os.path.join(OUTPUT_DIR, 'tables/')
FIGURES_DIR = os.path.join(OUTPUT_DIR, 'figures/')

os.makedirs(TABLES_DIR, exist_ok=True)
os.makedirs(FIGURES_DIR, exist_ok=True)

# STROBE counts
strobe = {}

def load_csv(name):
    return pd.read_csv(os.path.join(DATA_DIR, f"{name}.csv"))

# Phase 1: Data Preprocessing and Index Construction
demo = load_csv('DEMO_J')
strobe['initial'] = len(demo)

# Merge datasets
datasets = ['DPQ_J', 'HSQ_J', 'SLQ_J', 'DLQ_J', 'FSQ_J', 'BMX_J']
df = demo[['SEQN', 'RIAGENDR', 'RIDRETH3', 'INDFMPIR', 'WTMEC2YR', 'SDMVSTRA', 'SDMVPSU', 'RIDAGEYR']]

for ds_name in datasets:
    ds = load_csv(ds_name)
    df = df.merge(ds, on='SEQN', how='inner')

strobe['after_merge'] = len(df)

# Cleaning and Component Construction
# 1. PHQ-9 (DPQ010-DPQ090)
phq_cols = [f'DPQ{str(i).zfill(3)}' for i in range(10, 100, 10)]
for col in phq_cols:
    df[col] = df[col].apply(lambda x: x if x in [0, 1, 2, 3] else np.nan)
df['phq9_score'] = df[phq_cols].sum(axis=1, skipna=False)

# 2. General Health (HSD010)
# 1=Excellent, 2=Very good, 3=Good, 4=Fair, 5=Poor
# Higher values already indicate poorer health
df['health_burden'] = df['HSD010'].apply(lambda x: x if x in [1, 2, 3, 4, 5] else np.nan)

# 3. Sleep Duration (SLD012)
# Deviation from 7.5
df['sleep_hours'] = df['SLD012'].apply(lambda x: x if x <= 24 else np.nan)
df['sleep_dev'] = np.abs(df['sleep_hours'] - 7.5)

# 4. Cognitive Difficulty (DLQ040)
# 1=Yes, 2=No
df['cog_burden'] = df['DLQ040'].apply(lambda x: 1 if x == 1 else (0 if x == 2 else np.nan))

# 5. Food Security (FSDHH)
# 1=Full, 2=Marginal, 3=Low, 4=Very Low
df['food_burden'] = df['FSDHH'].apply(lambda x: x if x in [1, 2, 3, 4] else np.nan)

# 6. BMI (BMXBMI)
df['bmi'] = df['BMXBMI']

# Drop NAs for PBI components
pbi_components = ['phq9_score', 'health_burden', 'sleep_dev', 'cog_burden', 'food_burden', 'bmi']
df = df.dropna(subset=pbi_components)
strobe['after_component_na'] = len(df)

# Outlier screening (|z| > 4) for continuous variables
continuous_comps = ['phq9_score', 'sleep_dev', 'bmi']
for col in continuous_comps:
    mean = df[col].mean()
    std = df[col].std()
    z = (df[col] - mean) / std
    df = df[np.abs(z) <= 4]

strobe['after_outliers'] = len(df)

# Categorical levels < 5% rule
# Components: health_burden (5 levels), cog_burden (2 levels), food_burden (4 levels)
# Demographics: Gender, Race, Poverty_Level
df['Gender'] = df['RIAGENDR'].map({1: 'Male', 2: 'Female'})
df['Race'] = df['RIDRETH3'].map({
    1: 'Mexican American', 2: 'Other Hispanic', 3: 'Non-Hispanic White',
    4: 'Non-Hispanic Black', 6: 'Non-Hispanic Asian', 7: 'Other/Multi'
})
df['Poverty_Level'] = pd.cut(df['INDFMPIR'], bins=[0, 1, 2, 4, 5], 
                             labels=['<1.0', '1.0-2.0', '2.0-4.0', '>4.0'])

categorical_vars = ['Gender', 'Race', 'Poverty_Level', 'cog_burden', 'food_burden', 'health_burden']
for var in categorical_vars:
    counts = df[var].value_counts(normalize=True)
    small_levels = counts[counts < 0.05].index.tolist()
    if small_levels:
        df = df[~df[var].isin(small_levels)]
        print(f"Removed levels {small_levels} from {var} due to <5% membership")

strobe['after_categorical_5pct'] = len(df)

# Standardize components and compute PBI
for col in pbi_components:
    mean = df[col].mean()
    std = df[col].std()
    df[f'{col}_z'] = (df[col] - mean) / std

df['PBI'] = df[[f'{col}_z' for col in pbi_components]].sum(axis=1)

# Summary statistics table (Demographics)
summary_stats = []

# Age
age_mean = (df['RIDAGEYR'] * df['WTMEC2YR']).sum() / df['WTMEC2YR'].sum()
age_std = np.sqrt(((df['RIDAGEYR'] - age_mean)**2 * df['WTMEC2YR']).sum() / df['WTMEC2YR'].sum())
summary_stats.append({'Variable': 'Age', 'Level': '', 'Mean/Percentage': f"{age_mean:.2f}", 'SD/N': f"{age_std:.2f}"})

# Gender, Race, Poverty Level
for var in ['Gender', 'Race', 'Poverty_Level']:
    weighted_counts = df.groupby(var, observed=True)['WTMEC2YR'].sum()
    total_weight = weighted_counts.sum()
    percentages = (weighted_counts / total_weight) * 100
    for level, pct in percentages.items():
        n = df[df[var] == level].shape[0]
        summary_stats.append({'Variable': var, 'Level': level, 'Mean/Percentage': f"{pct:.2f}%", 'SD/N': f"{n}"})

summary_df = pd.DataFrame(summary_stats)
summary_df.to_latex(os.path.join(TABLES_DIR, 'demographics.tex'), index=False)

# Mean PBI by Gender, Race, and Poverty Level
pbi_means = []
for var in ['Gender', 'Race', 'Poverty_Level']:
    groups = df.groupby(var, observed=True)
    for name, group in groups:
        weighted_pbi = (group['PBI'] * group['WTMEC2YR']).sum() / group['WTMEC2YR'].sum()
        # Simple SE estimate
        weighted_var = ((group['PBI'] - weighted_pbi)**2 * group['WTMEC2YR']).sum() / group['WTMEC2YR'].sum()
        se = np.sqrt(weighted_var / len(group))
        pbi_means.append({'Variable': var, 'Level': name, 'Mean PBI': f"{weighted_pbi:.3f}", 'SE': f"{se:.3f}"})

pbi_means_df = pd.DataFrame(pbi_means)
pbi_means_df.to_latex(os.path.join(TABLES_DIR, 'pbi_by_demographics.tex'), index=False)

# PBI distribution plot
plt.figure(figsize=(10, 6))
sns.histplot(df['PBI'], kde=True, color='skyblue')
plt.title('Distribution of Psychological Burden Index (PBI)')
plt.xlabel('PBI Score')
plt.ylabel('Frequency')
plt.axvline(df['PBI'].mean(), color='red', linestyle='--', label=f'Mean: {df["PBI"].mean():.2f}')
plt.legend()
plt.savefig(os.path.join(FIGURES_DIR, 'pbi_distribution.png'))

# STROBE diagram data counts
with open(os.path.join(OUTPUT_DIR, 'strobe_counts.txt'), 'w') as f:
    for key, val in strobe.items():
        f.write(f"{key}: {val}\n")

# Results Summary
with open(os.path.join(STUDY_DIR, '04-analysis/results_summary.md'), 'w') as f:
    f.write("# Analysis Results Summary\n\n")
    f.write(f"Final analytic sample size: {len(df)}\n\n")
    f.write("## Key Findings\n")
    f.write(f"The mean Psychological Burden Index (PBI) was {df['PBI'].mean():.2f} (SD: {df['PBI'].std():.2f}).\n")
    
    # Highlight highest/lowest
    max_pbi_race = pbi_means_df[pbi_means_df['Variable'] == 'Race'].sort_values('Mean PBI', ascending=False).iloc[0]
    f.write(f"- Highest PBI by Race: {max_pbi_race['Level']} ({max_pbi_race['Mean PBI']})\n")
    
    max_pbi_pov = pbi_means_df[pbi_means_df['Variable'] == 'Poverty_Level'].sort_values('Mean PBI', ascending=False).iloc[0]
    f.write(f"- Highest PBI by Poverty Level: {max_pbi_pov['Level']} ({max_pbi_pov['Mean PBI']})\n")

print("Analysis complete. Outputs saved to 04-analysis/outputs/")
