/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 24_lag_lead_repayment_analysis.sql
============================================================

ANALYSIS:
LAG AND LEAD REPAYMENT HISTORY

PURPOSE:
Compare repayment status across consecutive historical
months for each customer.

SQL CONCEPTS:
- LAG()
- LEAD()
- OVER()
- PARTITION BY
- ORDER BY
- CROSS APPLY

OUTPUT:
- Customer_ID
- Statement_Month
- Repayment_Status
- Previous_Month_Status
- Next_Month_Status

NOTE:
The dataset contains historical repayment records.
Month order follows the dataset's documented sequence.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Monthly_Repayment AS
(
    SELECT
        C.ID,
        C.DEFAULT_NEXT_MONTH,
        M.Month_Order,
        M.Statement_Month,
        M.Repayment_Status

    FROM [staging].[CreditCardCustomers] AS C

    CROSS APPLY
    (
        VALUES
            (1, 'April', C.PAY_6),
            (2, 'May', C.PAY_5),
            (3, 'June', C.PAY_4),
            (4, 'July', C.PAY_3),
            (5, 'August', C.PAY_2),
            (6, 'September', C.PAY_0)
    ) AS M(Month_Order, Statement_Month, Repayment_Status)
),
Repayment_Comparison AS
(
    SELECT
        ID,
        Month_Order,
        Statement_Month,
        Repayment_Status,

        LAG(Repayment_Status) OVER
        (
            PARTITION BY ID
            ORDER BY Month_Order
        ) AS Previous_Month_Status,

        LEAD(Repayment_Status) OVER
        (
            PARTITION BY ID
            ORDER BY Month_Order
        ) AS Next_Month_Status

    FROM Monthly_Repayment
)
SELECT TOP 60
    ID AS Customer_ID,
    Statement_Month,
    Repayment_Status,
    Previous_Month_Status,
    Next_Month_Status

FROM Repayment_Comparison

ORDER BY Customer_ID, Month_Order;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
