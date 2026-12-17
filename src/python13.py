import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats

# Ensure output directory exists
os.makedirs('src/output', exist_ok=True)

df = pd.read_csv('project-main/Dataset/PAYMENT_TRANSACTION.csv')

# Group processing time by branch_id
branch_groups = [group['processing_time_sec'].dropna().values for name, group in df.groupby('branch_id')]

f_stat, p_val = stats.f_oneway(*branch_groups)

branch_means = df.groupby('branch_id')['processing_time_sec'].mean().sort_values()
best_branch = branch_means.index[0]
worst_branch = branch_means.index[-1]

report_lines = [
    "================ TASK 13: ONE-WAY ANOVA REPORT ================",
    f"F-statistic:               {f_stat:.4f}",
    f"p-value:                   {p_val:.4e}",
    f"Best Performing Branch:    {best_branch} (Mean: {branch_means.iloc[0]:.2f}s)",
    f"Worst Performing Branch:   {worst_branch} (Mean: {branch_means.iloc[-1]:.2f}s)",
    "===============================================================",
    "\nBranch Mean Processing Times (Seconds):",
    branch_means.to_string()
]

report_text = "\n".join(report_lines)
print(report_text)

# Save text report to output folder
with open('src/output/task13_anova_report.txt', 'w') as f:
    f.write(report_text)

# Save visualization chart to output folder
plt.figure(figsize=(12, 6))
df.boxplot(column='processing_time_sec', by='branch_id', grid=False)
plt.title('Processing Time Latency Distribution Across Branches')
plt.suptitle('')
plt.xlabel('Branch ID')
plt.ylabel('Processing Time (sec)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('src/output/task13_branch_latency.png', dpi=300, bbox_inches="tight")
print("Graph saved as task13")
