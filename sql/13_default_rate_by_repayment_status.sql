/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 13_default_rate_by_repayment_status.sql
============================================================

ANALYSIS:
DEFAULT RATE BY REPAYMENT STATUS

PURPOSE:
Measure the historical default rate for each PAY_0 status.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Repayment_Status
- Total_Customers
- Default_Customers
- Non_Default_Customers
- Default_Rate_Percentage

NOTE:
Small repayment-status groups may have unstable rates.
This analysis shows association, not causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    PAY_0 AS Repayment_Status,

    COUNT(*) AS Total_Customers,

    SUM(CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 1
        ELSE 0
    END) AS Default_Customers,

    SUM(CASE
        WHEN DEFAULT_NEXT_MONTH = 0 THEN 1
        ELSE 0
    END) AS Non_Default_Customers,

    CAST(
        100.0 * SUM(CASE
            WHEN DEFAULT_NEXT_MONTH = 1 THEN 1
            ELSE 0
        END) / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage

FROM [staging].[CreditCardCustomers]

GROUP BY PAY_0

ORDER BY PAY_0;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
