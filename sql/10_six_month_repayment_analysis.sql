/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 10_six_month_repayment_analysis.sql
============================================================

ANALYSIS: SIX-MONTH REPAYMENT HISTORY

PURPOSE:
Analyze default rates across repayment statuses for
six historical months.

SOURCE:
staging.CreditCardCustomers

REPAYMENT COLUMNS:
PAY_0 = September
PAY_2 = August
PAY_3 = July
PAY_4 = June
PAY_5 = May
PAY_6 = April

OUTPUT:
- Analysis_Month
- Repayment_Status
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
Special repayment codes are retained.
Small groups may have unstable rates.
This is descriptive historical analysis, not causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    Repayment_Month AS Analysis_Month,
    Repayment_Status,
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

FROM
(
    SELECT 'September' AS Repayment_Month,
           PAY_0 AS Repayment_Status,
           DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]

    UNION ALL

    SELECT 'August', PAY_2, DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]

    UNION ALL

    SELECT 'July', PAY_3, DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]

    UNION ALL

    SELECT 'June', PAY_4, DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]

    UNION ALL

    SELECT 'May', PAY_5, DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]

    UNION ALL

    SELECT 'April', PAY_6, DEFAULT_NEXT_MONTH
    FROM [staging].[CreditCardCustomers]
) AS Repayment_History

GROUP BY
    Repayment_Month,
    Repayment_Status;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
