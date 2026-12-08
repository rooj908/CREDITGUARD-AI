/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 02_default_by_credit_limit.sql
============================================================

ANALYSIS: DEFAULT RATE BY CREDIT LIMIT

PURPOSE:
Analyze customer default rates across credit limit ranges.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Credit_Limit_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
These are descriptive historical results.
Association does not establish causation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN LIMIT_BAL <= 50000 THEN '0 - 50,000'
        WHEN LIMIT_BAL <= 100000 THEN '50,001 - 100,000'
        WHEN LIMIT_BAL <= 200000 THEN '100,001 - 200,000'
        WHEN LIMIT_BAL <= 300000 THEN '200,001 - 300,000'
        WHEN LIMIT_BAL <= 500000 THEN '300,001 - 500,000'
        ELSE '500,001 - 1,000,000'
    END AS Credit_Limit_Group,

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

FROM [staging].[CreditCardCustomers]

GROUP BY
    CASE
        WHEN LIMIT_BAL <= 50000 THEN '0 - 50,000'
        WHEN LIMIT_BAL <= 100000 THEN '50,001 - 100,000'
        WHEN LIMIT_BAL <= 200000 THEN '100,001 - 200,000'
        WHEN LIMIT_BAL <= 300000 THEN '200,001 - 300,000'
        WHEN LIMIT_BAL <= 500000 THEN '300,001 - 500,000'
        ELSE '500,001 - 1,000,000'
    END;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
