/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 05_default_by_gender.sql
============================================================

ANALYSIS: DEFAULT RATE BY GENDER

PURPOSE:
Describe historical default rates across gender categories.

SOURCE:
staging.CreditCardCustomers

DATASET CODES:
1 = Male
2 = Female

OUTPUT:
- Gender_Category
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

IMPORTANT:
Gender is a sensitive characteristic.
This analysis is for historical auditing and fairness review
only. Gender must not be used to determine individual
creditworthiness.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN SEX = 1 THEN 'Male'
        WHEN SEX = 2 THEN 'Female'
        ELSE 'Unknown / Undocumented'
    END AS Gender_Category,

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
        WHEN SEX = 1 THEN 'Male'
        WHEN SEX = 2 THEN 'Female'
        ELSE 'Unknown / Undocumented'
    END;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
