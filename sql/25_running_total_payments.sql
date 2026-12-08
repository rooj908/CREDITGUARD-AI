/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 25_running_total_payments.sql
============================================================

ANALYSIS:
RUNNING TOTAL OF MONTHLY PAYMENTS

PURPOSE:
Calculate cumulative payment amounts across six months
for each customer.

SQL CONCEPTS:
- SUM() OVER()
- PARTITION BY
- ORDER BY
- ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
- CROSS APPLY

OUTPUT:
- Customer_ID
- Payment_Month
- Monthly_Payment
- Running_Total_Payment

NOTE:
This is a historical payment summary, not a lending rule.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Monthly_Payments AS
(
    SELECT
        C.ID,
        M.Month_Order,
        M.Payment_Month,
        M.Monthly_Payment

    FROM [staging].[CreditCardCustomers] AS C

    CROSS APPLY
    (
        VALUES
            (1, 'April', C.PAY_AMT6),
            (2, 'May', C.PAY_AMT5),
            (3, 'June', C.PAY_AMT4),
            (4, 'July', C.PAY_AMT3),
            (5, 'August', C.PAY_AMT2),
            (6, 'September', C.PAY_AMT1)
    ) AS M(Month_Order, Payment_Month, Monthly_Payment)
),
Running_Payments AS
(
    SELECT
        ID,
        Month_Order,
        Payment_Month,
        Monthly_Payment,

        SUM(Monthly_Payment) OVER
        (
            PARTITION BY ID
            ORDER BY Month_Order
            ROWS BETWEEN UNBOUNDED PRECEDING
            AND CURRENT ROW
        ) AS Running_Total_Payment

    FROM Monthly_Payments
)
SELECT TOP 60
    ID AS Customer_ID,
    Payment_Month,
    Monthly_Payment,
    Running_Total_Payment

FROM Running_Payments

ORDER BY Customer_ID, Month_Order;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
