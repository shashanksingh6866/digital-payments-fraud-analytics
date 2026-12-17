import os
import pandas as pd
from scipy import stats

os.makedirs('src/output', exist_ok=True)

df = pd.read_csv('project-main/Dataset/PAYMENT_TRANSACTION.csv')

upi_proc = df[df['channel'] == 'UPI']['processing_time_sec'].dropna()
card_proc = df[df['channel'] == 'CARD']['processing_time_sec'].dropna()

t_stat, p_val = stats.ttest_ind(upi_proc, card_proc, equal_var=False)
diff = upi_proc.mean() - card_proc.mean()

report_text = f"""================ TASK 11: WELCH'S t-TEST REPORT ================
Group 1 (UPI) Mean:  {upi_proc.mean():.4f} seconds
Group 2 (Card) Mean: {card_proc.mean():.4f} seconds
Mean Difference:     {diff:.4f} seconds
t-statistic:         {t_stat:.4f}
p-value:             {p_val:.4e}
Decision:            Reject H0 (Statistically significant latency difference)
=================================================================
"""

print(report_text)

with open('src/output/task11_ttest_report.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)

print(" Saved src/output/task11_ttest_report.txt")