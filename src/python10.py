import os
import pandas as pd

# Ensure src/output directory exists
os.makedirs('src/output', exist_ok=True)

df = pd.read_csv('project-main/Dataset/PAYMENT_TRANSACTION.csv')
df_clean = df[df['amount'] > 0].copy()

def get_stats_text(series, name):
    mean_val = series.mean()
    median_val = series.median()
    mode_val = series.mode()[0]
    var_val = series.var()
    std_val = series.std()
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    p90 = series.quantile(0.90)
    p95 = series.quantile(0.95)
    p99 = series.quantile(0.99)
    skew = series.skew()
    
    return f"""=== {name} ===
Count:              {len(series):,}
Mean:               ₹ {mean_val:,.2f}
Median (P50):       ₹ {median_val:,.2f}
Mode:               ₹ {mode_val:,.2f}
Variance:           {var_val:,.2f}
Std Deviation (σ):  ₹ {std_val:,.2f}
Q1 (25th Pct):      ₹ {q1:,.2f}
Q3 (75th Pct):      ₹ {q3:,.2f}
IQR:                ₹ {iqr:,.2f}
P90:                ₹ {p90:,.2f}
P95:                ₹ {p95:,.2f}
P99:                ₹ {p99:,.2f}
Skewness:           {skew:.4f}
"""

raw_stats = get_stats_text(df['amount'], "Raw Dataset Amount Stats")
clean_stats = get_stats_text(df_clean['amount'], "Cleaned Dataset Amount Stats")

report_text = raw_stats + "\n" + clean_stats
print(report_text)

with open('src/output/task10_descriptive_stats_report.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)

print(" Saved src/output/task10_descriptive_stats_report.txt")