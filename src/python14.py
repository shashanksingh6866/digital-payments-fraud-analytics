import os
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs('src/output', exist_ok=True)

df_tx = pd.read_csv('project-main/Dataset/PAYMENT_TRANSACTION.csv')
df_acc = pd.read_csv('project-main/DataSet/ACCOUNT.csv')

merged = df_tx.merge(df_acc, on='account_id', how='left')

num_cols = ['amount', 'processing_time_sec', 'transaction_risk_score', 'ip_risk_score']
corr_matrix = merged[num_cols].corr()

print("================ TASK 14: CORRELATION MATRIX ================")
print(corr_matrix)
print("=============================================================")

# Save matrix CSV to output folder
corr_matrix.to_csv('src/output/task14_correlation_matrix.csv')

# Plot and save heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap='Blues', fmt='.4f', linewidths=0.5)
plt.title('Correlation Matrix of Transaction & Risk Features')
plt.tight_layout()
plt.savefig('src/output/task14_correlation_heatmap.png', dpi=300)

print("\n Saved output/task14_correlation_matrix.csv and output/task14_correlation_heatmap.png")