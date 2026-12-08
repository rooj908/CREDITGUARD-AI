/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 19_customer_repayment_summary.sql
============================================================

ANALYSIS:
CUSTOMER-LEVEL REPAYMENT SUMMARY

PURPOSE:
Create a descriptive repayment summary for each record.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Customer_ID
- Maximum_Repayment_Status
- Delayed_Months
- Total_Payment_Amount
- Default_Status

NOTE:
Dataset IDs are anonymous identifiers.
This summary is not a validated credit risk score.
Positive repayment statuses indicate reported delay.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    ID AS Customer_ID,

    (
        SELECT MAX(V.Repayment_Status)
        FROM (VALUES
            (PAY_0),
            (PAY_2),
            (PAY_3),
            (PAY_4),
            (PAY_5),
            (PAY_6)
        ) AS V(Repayment_Status)
    ) AS Maximum_Repayment_Status,

    (CASE WHEN PAY_0 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_2 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_3 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_4 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_5 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_6 > 0 THEN 1 ELSE 0 END)
    AS Delayed_Months,

    (
        PAY_AMT1 + PAY_AMT2 + PAY_AMT3 +
        PAY_AMT4 + PAY_AMT5 + PAY_AMT6
    ) AS Total_Payment_Amount,

    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Default_Status

FROM [staging].[CreditCardCustomers]
ORDER BY ID;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
