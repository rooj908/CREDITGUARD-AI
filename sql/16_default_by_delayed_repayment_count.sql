/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 16_default_by_delayed_repayment_count.sql
============================================================

ANALYSIS:
DEFAULT RATE BY DELAYED REPAYMENT COUNT

PURPOSE:
Count repayment months with a positive delay status
across six historical months.

DELAY RULE:
Positive PAY status = reported months of payment delay.
Negative and zero statuses are not counted as positive delays.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Delayed_Months
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
This is historical descriptive analysis.
It does not establish causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Repayment_Count AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        (CASE WHEN PAY_0 > 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_2 > 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_3 > 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_4 > 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_5 > 0 THEN 1 ELSE 0 END) +
        (CASE WHEN PAY_6 > 0 THEN 1 ELSE 0 END)
        AS Delayed_Months

    FROM [staging].[CreditCardCustomers]
)
SELECT
    Delayed_Months,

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

FROM Repayment_Count

GROUP BY Delayed_Months

ORDER BY Delayed_Months;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
