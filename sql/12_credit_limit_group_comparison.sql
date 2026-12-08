/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 12_credit_limit_group_comparison.sql
============================================================

ANALYSIS:
DEFAULT VS NON-DEFAULT CREDIT LIMIT COMPARISON

PURPOSE:
Compare credit limit statistics between customers who
defaulted and customers who did not default.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Customer_Status
- Total_Customers
- Average_Credit_Limit
- Minimum_Credit_Limit
- Maximum_Credit_Limit

INTERPRETATION:
This is a historical descriptive comparison.
It does not establish causation or predict an individual's
creditworthiness.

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

    CAST(
        AVG(CAST(LIMIT_BAL AS DECIMAL(18,2)))
        AS DECIMAL(18,2)
    ) AS Average_Credit_Limit,

    MIN(LIMIT_BAL) AS Minimum_Credit_Limit,

    MAX(LIMIT_BAL) AS Maximum_Credit_Limit

FROM [staging].[CreditCardCustomers]

GROUP BY DEFAULT_NEXT_MONTH

ORDER BY DEFAULT_NEXT_MONTH;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
