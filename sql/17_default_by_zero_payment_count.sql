/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 17_default_by_zero_payment_count.sql
============================================================

ANALYSIS:
DEFAULT RATE BY ZERO PAYMENT MONTHS

PURPOSE:
Count months with zero recorded payment amounts across
six historical months and compare default rates.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Zero_Payment_Months
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
A zero payment amount does not necessarily mean a missed
payment. This is descriptive historical analysis only.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Payment_Count AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        (CASE WHEN PAY_AMT1 = 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_AMT2 = 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_AMT3 = 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_AMT4 = 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_AMT5 = 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_AMT6 = 0 THEN 1 ELSE 0 END)
        AS Zero_Payment_Months

    FROM [staging].[CreditCardCustomers]
)
SELECT
    Zero_Payment_Months,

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

FROM Payment_Count

GROUP BY Zero_Payment_Months

ORDER BY Zero_Payment_Months;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
