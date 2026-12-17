-- Run 01_CREATE_SCHEMA.sql first.
-- Then execute this script with F5 / Run Script in Oracle SQL Developer.
SET DEFINE OFF;

@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_BRANCH.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_CUSTOMER.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_CUSTOMER_KYC.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_ACCOUNT.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_MERCHANT.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_PAYMENT_TRANSACTION.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_PAYMENT_EVENT.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_FRAUD_ALERT.sql
@C:\Users\Administrator\Downloads\DataSet\sql_insert_scripts\02_INSERT_EXPERIMENT_ASSIGNMENT.sql

PROMPT === DATA LOAD COMPLETED ===
