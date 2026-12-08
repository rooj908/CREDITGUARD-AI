/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 06_default_by_marriage.sql
============================================================

ANALYSIS: DEFAULT RATE BY MARRIAGE STATUS

PURPOSE:
Describe historical default rates across marriage categories.

SOURCE:
staging.CreditCardCustomers

DATASET CODES:
1 = Married
2 = Single
3 = Others
0 = Unknown / Undocumented

OUTPUT:
- Marriage_Category
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

IMPORTANT:
Marriage status is sensitive personal information.
This analysis is for historical auditing only and must not
be used to determine individual creditworthiness.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN MARRIAGE = 1 THEN 'Married'
        WHEN MARRIAGE = 2 THEN 'Single'
        WHEN MARRIAGE = 3 THEN 'Others'
        ELSE 'Unknown / Undocumented'
    END AS Marriage_Category,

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
        WHEN MARRIAGE = 1 THEN 'Married'
        WHEN MARRIAGE = 2 THEN 'Single'
        WHEN MARRIAGE = 3 THEN 'Others'
        ELSE 'Unknown / Undocumented'
    END;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
