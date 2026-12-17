import os
import pandas as pd
import numpy as np

# Ensure output directory exists
os.makedirs('src/output', exist_ok=True)

input_path = 'project-main/DataSet/PAYMENT_TRANSACTION.csv'
clean_output_path = 'src/output/clean_payment_transaction.csv'
recon_report_path = 'src/output/task15_reconciliation_report.txt'

chunk_size = 10000
clean_chunks = []

source_row_count = 0
duplicate_count = 0
invalid_amount_count = 0
null_key_count = 0
source_amount_total = 0.0

seen_tx_ids = set()

# Process file in chunks
for chunk in pd.read_csv(input_path, chunksize=chunk_size):
    source_row_count += len(chunk)
    source_amount_total += chunk['amount'].sum(skipna=True)
    
    # Audit rules
    null_keys = chunk['transaction_id'].isnull() | chunk['account_id'].isnull()
    null_key_count += null_keys.sum()
    
    invalid_amts = (chunk['amount'] <= 0) | chunk['amount'].isnull()
    invalid_amount_count += invalid_amts.sum()
    
    dups = chunk['transaction_id'].isin(seen_tx_ids) | chunk['transaction_id'].duplicated()
    duplicate_count += dups.sum()
    
    seen_tx_ids.update(chunk['transaction_id'].dropna().unique())
    
    # Filter clean rows
    clean_chunk = chunk[~null_keys & ~invalid_amts & ~dups].copy()
    
    # Standardize data types
    clean_chunk['transaction_date'] = pd.to_datetime(clean_chunk['transaction_date'])
    clean_chunk['channel'] = clean_chunk['channel'].str.upper().str.strip()
    clean_chunk['status'] = clean_chunk['status'].str.upper().str.strip()
    
    clean_chunks.append(clean_chunk)

df_clean = pd.concat(clean_chunks, ignore_index=True)
df_clean.to_csv(clean_output_path, index=False)

clean_amount_total = df_clean['amount'].sum()
amount_diff = source_amount_total - clean_amount_total

report_text = f"""================ TASK 15 ETL RECONCILIATION REPORT ================
Source Row Count:         {source_row_count:,}
Clean Row Count:          {len(df_clean):,}
Duplicate Count:          {duplicate_count:,}
Invalid Amount Count:     {invalid_amount_count:,}
Null Key Count:           {null_key_count:,}
Source Amount Total:      ₹ {source_amount_total:,.2f}
Clean Amount Total:       ₹ {clean_amount_total:,.2f}
Amount Discrepancy:       ₹ {amount_diff:,.2f}
Output File Generated:    {clean_output_path}
===================================================================
"""

print(report_text)

with open(recon_report_path, 'w', encoding='utf-8') as f:
    f.write(report_text)

print(f" Saved {recon_report_path} and {clean_output_path}")