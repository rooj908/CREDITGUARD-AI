/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 08_monthly_payment_analysis.sql
============================================================

ANALYSIS: MONTHLY PAYMENT AMOUNT COMPARISON

PURPOSE:
Compare average monthly payment amounts between:
1. Default customers
2. Non-default customers

SOURCE:
staging.CreditCardCustomers

MONTHLY COLUMNS:
PAY_AMT1 = September
PAY_AMT2 = August
PAY_AMT3 = July
PAY_AMT4 = June
PAY_AMT5 = May
PAY_AMT6 = April

OUTPUT:
- Customer_Status
- Average_Payment_September
- Average_Payment_August
- Average_Payment_July
- Average_Payment_June
- Average_Payment_May
- Average_Payment_April

NOTE:
These are historical descriptive statistics.
Lower average payments do not establish causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Customer_Status,

    CAST(AVG(CAST(PAY_AMT1 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_September,

    CAST(AVG(CAST(PAY_AMT2 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_August,

    CAST(AVG(CAST(PAY_AMT3 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_July,

    CAST(AVG(CAST(PAY_AMT4 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_June,

    CAST(AVG(CAST(PAY_AMT5 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_May,

    CAST(AVG(CAST(PAY_AMT6 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Payment_April

FROM [staging].[CreditCardCustomers]

GROUP BY DEFAULT_NEXT_MONTH
ORDER BY DEFAULT_NEXT_MONTH;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
