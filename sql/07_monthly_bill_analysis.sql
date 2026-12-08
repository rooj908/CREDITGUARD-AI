/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 07_monthly_bill_analysis.sql
============================================================

ANALYSIS: MONTHLY BILL AMOUNT COMPARISON

PURPOSE:
Compare average monthly bill amounts between:
1. Default customers
2. Non-default customers

SOURCE:
staging.CreditCardCustomers

MONTHLY COLUMNS:
BILL_AMT1 = September
BILL_AMT2 = August
BILL_AMT3 = July
BILL_AMT4 = June
BILL_AMT5 = May
BILL_AMT6 = April

OUTPUT:
- Customer_Status
- Average_Bill_September
- Average_Bill_August
- Average_Bill_July
- Average_Bill_June
- Average_Bill_May
- Average_Bill_April

NOTE:
Amounts are historical dataset values.
This is descriptive analysis, not evidence of causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Customer_Status,

    CAST(AVG(CAST(BILL_AMT1 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_September,

    CAST(AVG(CAST(BILL_AMT2 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_August,

    CAST(AVG(CAST(BILL_AMT3 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_July,

    CAST(AVG(CAST(BILL_AMT4 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_June,

    CAST(AVG(CAST(BILL_AMT5 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_May,

    CAST(AVG(CAST(BILL_AMT6 AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Bill_April

FROM [staging].[CreditCardCustomers]

GROUP BY DEFAULT_NEXT_MONTH
ORDER BY DEFAULT_NEXT_MONTH;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
