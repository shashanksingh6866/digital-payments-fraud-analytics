-- Expected row counts for the supplied dataset
SELECT 'BRANCH' table_name, COUNT(*) row_count FROM branch
UNION ALL SELECT 'CUSTOMER', COUNT(*) FROM customer
UNION ALL SELECT 'CUSTOMER_KYC', COUNT(*) FROM customer_kyc
UNION ALL SELECT 'ACCOUNT', COUNT(*) FROM account
UNION ALL SELECT 'MERCHANT', COUNT(*) FROM merchant
UNION ALL SELECT 'PAYMENT_TRANSACTION', COUNT(*) FROM payment_transaction
UNION ALL SELECT 'PAYMENT_EVENT', COUNT(*) FROM payment_event
UNION ALL SELECT 'FRAUD_ALERT', COUNT(*) FROM fraud_alert
UNION ALL SELECT 'EXPERIMENT_ASSIGNMENT', COUNT(*) FROM experiment_assignment
ORDER BY table_name;

-- Referential integrity checks
SELECT COUNT(*) orphan_accounts
FROM account a LEFT JOIN customer c ON c.customer_id=a.customer_id
WHERE c.customer_id IS NULL;

SELECT COUNT(*) orphan_transactions
FROM payment_transaction t LEFT JOIN account a ON a.account_id=t.account_id
WHERE a.account_id IS NULL;

SELECT COUNT(*) orphan_events
FROM payment_event e LEFT JOIN payment_transaction t ON t.transaction_id=e.transaction_id
WHERE t.transaction_id IS NULL;

SELECT COUNT(*) orphan_alerts
FROM fraud_alert f LEFT JOIN payment_transaction t ON t.transaction_id=f.transaction_id
WHERE t.transaction_id IS NULL;
