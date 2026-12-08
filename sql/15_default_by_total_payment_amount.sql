/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 15_default_by_total_payment_amount.sql
============================================================

ANALYSIS:
DEFAULT RATE BY TOTAL SIX-MONTH PAYMENT AMOUNT

PURPOSE:
Compare historical default rates across groups based on
combined payment amounts from six months.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Payment_Amount_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
This analysis is descriptive.
It does not establish causation or determine an
individual customer's creditworthiness.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Payments AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CAST(
            PAY_AMT1 + PAY_AMT2 + PAY_AMT3 +
            PAY_AMT4 + PAY_AMT5 + PAY_AMT6
            AS DECIMAL(18,2)
        ) AS Total_Payment_Amount

    FROM [staging].[CreditCardCustomers]
),
Payment_Groups AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,
        Total_Payment_Amount,

        CASE
            WHEN Total_Payment_Amount = 0 THEN '1. Zero'
            WHEN Total_Payment_Amount <= 10000 THEN '2. 1 - 10,000'
            WHEN Total_Payment_Amount <= 50000 THEN '3. 10,001 - 50,000'
            WHEN Total_Payment_Amount <= 100000 THEN '4. 50,001 - 100,000'
            WHEN Total_Payment_Amount <= 300000 THEN '5. 100,001 - 300,000'
            ELSE '6. Above 300,000'
        END AS Payment_Amount_Group

    FROM Customer_Payments
)
SELECT
    Payment_Amount_Group,

    COUNT(*) AS Total_Customers,

    SUM(CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 1
        ELSE 0
    END) AS Default_Customers,

    CAST(
        100.0 * SUM(CASE
            WHEN DEFAULT_NEXT_MONTH = 1 THEN 1
            ELSE 0
        END) / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage

FROM Payment_Groups

GROUP BY Payment_Amount_Group

ORDER BY Payment_Amount_Group;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
