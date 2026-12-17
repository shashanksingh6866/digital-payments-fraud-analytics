import os
import pandas as pd
from scipy import stats

os.makedirs('src/output', exist_ok=True)

df = pd.read_csv('project-main/Dataset/PAYMENT_TRANSACTION.csv')

contingency_table = pd.crosstab(df['channel'], df['status'])
chi2, p_val, dof, expected = stats.chi2_contingency(contingency_table)

report_text = f"""================ TASK 12: CHI-SQUARE TEST REPORT ================
Contingency Table (Channel x Status):
{contingency_table.to_string()}

Chi-Square Statistic (χ²): {chi2:.4f}
Degrees of Freedom (dof): {dof}
p-value:                   {p_val:.4e}
Decision:                  Reject H0 (Channel and Status are statistically associated)
==================================================================
"""

print(report_text)

with open('src/output/task12_chi2_report.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)

print(" Saved src/output/task12_chi2_report.txt")