/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 22_customer_payment_ranking.sql
============================================================

ANALYSIS:
CUSTOMER PAYMENT RANKING USING CTE AND ROW_NUMBER

PURPOSE:
Rank customers within each repayment group based on
their total six-month payment amount.

SQL CONCEPTS:
- Common Table Expression (CTE)
- CASE
- ROW_NUMBER()
- PARTITION BY
- ORDER BY

OUTPUT:
- Customer_ID
- Repayment_Group
- Total_Payment_Amount
- Payment_Rank
- Default_Status

NOTE:
Ranking is descriptive and is not a creditworthiness score.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Payments AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        PAY_AMT1 + PAY_AMT2 + PAY_AMT3 +
        PAY_AMT4 + PAY_AMT5 + PAY_AMT6
        AS Total_Payment_Amount,

        CASE
            WHEN PAY_0 <= 0 THEN 'No Positive Delay'
            WHEN PAY_0 <= 2 THEN '1-2 Months Delay'
            ELSE 'More Than 2 Months Delay'
        END AS Repayment_Group

    FROM [staging].[CreditCardCustomers]
),
Customer_Ranking AS
(
    SELECT
        ID,
        Total_Payment_Amount,
        Repayment_Group,
        DEFAULT_NEXT_MONTH,

        ROW_NUMBER() OVER
        (
            PARTITION BY Repayment_Group
            ORDER BY Total_Payment_Amount DESC, ID ASC
        ) AS Payment_Rank

    FROM Customer_Payments
)
SELECT
    ID AS Customer_ID,
    Repayment_Group,
    Total_Payment_Amount,
    Payment_Rank,

    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Default_Status

FROM Customer_Ranking

WHERE Payment_Rank <= 10

ORDER BY Repayment_Group, Payment_Rank;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
