/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 09_credit_limit_default_analysis.sql
============================================================

ANALYSIS: CREDIT LIMIT VS DEFAULT

PURPOSE:
Compare average credit limits and default rates between
default and non-default customer groups.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Customer_Status
- Total_Customers
- Average_Credit_Limit
- Minimum_Credit_Limit
- Maximum_Credit_Limit
- Default_Rate_Percentage

NOTE:
This analysis describes historical associations.
It does not establish causation or justify individual
credit decisions.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Customer_Status,

    COUNT(*) AS Total_Customers,

    CAST(AVG(CAST(LIMIT_BAL AS DECIMAL(18,2))) AS DECIMAL(18,2))
        AS Average_Credit_Limit,

    MIN(LIMIT_BAL) AS Minimum_Credit_Limit,

    MAX(LIMIT_BAL) AS Maximum_Credit_Limit,

    CAST(
        100.0 * SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1 THEN 1 ELSE 0 END)
        / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage

FROM [staging].[CreditCardCustomers]

GROUP BY DEFAULT_NEXT_MONTH
ORDER BY DEFAULT_NEXT_MONTH;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
