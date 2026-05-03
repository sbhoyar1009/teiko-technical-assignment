import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Connect to database
conn = sqlite3.connect('cell_counts.db')

# Load data
df = pd.read_sql_query("SELECT * FROM samples", conn)

populations = ['b_cell', 'cd8_t_cell', 'cd4_t_cell', 'nk_cell', 'monocyte']

# Part 2: Data Overview
df['total_count'] = df[populations].sum(axis=1)
rows = []
for _, row in df.iterrows():
    sample = row['sample']
    total = row['total_count']
    for pop in populations:
        count = row[pop]
        perc = (count / total) * 100 if total > 0 else 0
        rows.append({'sample': sample, 'total_count': total, 'population': pop, 'count': count, 'percentage': perc})
summary_df = pd.DataFrame(rows)
summary_df.to_csv('cell_frequencies.csv', index=False)

# Part 3: Statistical Analysis
filtered_df = df[(df['condition'] == 'melanoma') & (df['treatment'] == 'miraclib') & (df['sample_type'] == 'PBMC') & (df['response'].isin(['yes', 'no']))]
filtered_df['total_count'] = filtered_df[populations].sum(axis=1)
for pop in populations:
    filtered_df[f'{pop}_perc'] = (filtered_df[pop] / filtered_df['total_count']) * 100

# Boxplots
for pop in populations:
    plt.figure(figsize=(8, 6))
    sns.boxplot(data=filtered_df, x='response', y=f'{pop}_perc')
    plt.title(f'{pop.replace("_", " ").title()} Percentage: Responders vs Non-Responders')
    plt.xlabel('Response')
    plt.ylabel('Percentage')
    plt.savefig(f'{pop}_boxplot.png')
    plt.close()

# Statistical tests
results = []
for pop in populations:
    resp = filtered_df[filtered_df['response'] == 'yes'][f'{pop}_perc']
    nonresp = filtered_df[filtered_df['response'] == 'no'][f'{pop}_perc']
    if len(resp) > 1 and len(nonresp) > 1:
        t_stat, p_val = stats.ttest_ind(resp, nonresp)
    else:
        t_stat, p_val = float('nan'), float('nan')
    results.append({'population': pop, 't_stat': t_stat, 'p_value': p_val, 'significant': p_val < 0.05 if not pd.isna(p_val) else False})
stats_df = pd.DataFrame(results)
stats_df.to_csv('statistical_analysis.csv', index=False)

# Part 4: Data Subset Analysis
subset_df = df[(df['condition'] == 'melanoma') & (df['sample_type'] == 'PBMC') & (df['time_from_treatment_start'] == 0) & (df['treatment'] == 'miraclib')]

samples_per_project = subset_df.groupby('project').size().reset_index(name='sample_count')
subjects_resp = subset_df.drop_duplicates('subject').groupby('response').size().reset_index(name='subject_count')
subjects_sex = subset_df.drop_duplicates('subject').groupby('sex').size().reset_index(name='subject_count')

with open('subset_analysis.txt', 'w') as f:
    f.write("Samples per project:\n")
    f.write(samples_per_project.to_string(index=False))
    f.write("\n\nSubjects by response:\n")
    f.write(subjects_resp.to_string(index=False))
    f.write("\n\nSubjects by sex:\n")
    f.write(subjects_sex.to_string(index=False))

conn.close()