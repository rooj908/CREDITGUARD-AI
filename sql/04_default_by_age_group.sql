/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 04_default_by_age_group.sql
============================================================

ANALYSIS: DEFAULT RATE BY AGE GROUP

PURPOSE:
Analyze historical default rates across age groups.

SOURCE:
staging.CreditCardCustomers

AGE GROUPS:
21-30
31-40
41-50
51-60
61-70
71-79

OUTPUT:
- Age_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
This is descriptive historical analysis only.
Age is a sensitive characteristic and should not be used
as an individual credit decision feature without appropriate
legal and fairness review.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN AGE BETWEEN 21 AND 30 THEN '21-30'
        WHEN AGE BETWEEN 31 AND 40 THEN '31-40'
        WHEN AGE BETWEEN 41 AND 50 THEN '41-50'
        WHEN AGE BETWEEN 51 AND 60 THEN '51-60'
        WHEN AGE BETWEEN 61 AND 70 THEN '61-70'
        WHEN AGE BETWEEN 71 AND 79 THEN '71-79'
        ELSE 'Outside Expected Range'
    END AS Age_Group,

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
        WHEN AGE BETWEEN 21 AND 30 THEN '21-30'
        WHEN AGE BETWEEN 31 AND 40 THEN '31-40'
        WHEN AGE BETWEEN 41 AND 50 THEN '41-50'
        WHEN AGE BETWEEN 51 AND 60 THEN '51-60'
        WHEN AGE BETWEEN 61 AND 70 THEN '61-70'
        WHEN AGE BETWEEN 71 AND 79 THEN '71-79'
        ELSE 'Outside Expected Range'
    END;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
