/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 27_customer_analytics_view.sql
============================================================

ANALYSIS:
CUSTOMER ANALYTICS VIEW

PURPOSE:
Create a reusable customer-level analytics view.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Customer_ID
- Credit_Limit
- Age
- Total_Bill_Amount
- Total_Payment_Amount
- Delayed_Months
- Maximum_Repayment_Status
- Default_Status

NOTE:
This view is designed for historical analytics and
dashboard reporting. It is not a validated credit score.

============================================================
*/

USE [CREDITGUARD_AI];
GO

CREATE OR ALTER VIEW [analytics].[vw_Customer_Analytics]
AS

SELECT
    ID AS Customer_ID,
    LIMIT_BAL AS Credit_Limit,
    AGE AS Age,

    BILL_AMT1 + BILL_AMT2 + BILL_AMT3 +
    BILL_AMT4 + BILL_AMT5 + BILL_AMT6
    AS Total_Bill_Amount,

    PAY_AMT1 + PAY_AMT2 + PAY_AMT3 +
    PAY_AMT4 + PAY_AMT5 + PAY_AMT6
    AS Total_Payment_Amount,

    (CASE WHEN PAY_0 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_2 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_3 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_4 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_5 > 0 THEN 1 ELSE 0 END) +
    (CASE WHEN PAY_6 > 0 THEN 1 ELSE 0 END)
    AS Delayed_Months,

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

    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Default_Status

FROM [staging].[CreditCardCustomers];
GO

-- VALIDATE VIEW

SELECT TOP 10 *
FROM [analytics].[vw_Customer_Analytics]
ORDER BY Customer_ID;
GO

-- CHECK TOTAL RECORDS

SELECT COUNT(*) AS Total_View_Records
FROM [analytics].[vw_Customer_Analytics];
GO

/*
============================================================
END OF ANALYTICS VIEW
============================================================
*/
