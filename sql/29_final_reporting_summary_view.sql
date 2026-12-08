/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 29_final_reporting_summary_view.sql
============================================================

ANALYSIS:
FINAL REPORTING SUMMARY VIEW

PURPOSE:
Create a reusable reporting view for the dashboard.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Total_Customers
- Default_Customers
- Non_Default_Customers
- Default_Rate_Percentage
- Non_Default_Rate_Percentage
- Average_Credit_Limit
- Average_Age

NOTE:
Historical dataset summary only.
Not a live banking report or production lending system.

============================================================
*/

USE [CREDITGUARD_AI];
GO

CREATE OR ALTER VIEW [analytics].[vw_Final_Reporting_Summary]
AS

SELECT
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
        END) / NULLIF(COUNT(*), 0)
        AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage,

    CAST(
        100.0 * SUM(CASE
            WHEN DEFAULT_NEXT_MONTH = 0 THEN 1
            ELSE 0
        END) / NULLIF(COUNT(*), 0)
        AS DECIMAL(10,2)
    ) AS Non_Default_Rate_Percentage,

    CAST(AVG(CAST(LIMIT_BAL AS DECIMAL(18,2)))
        AS DECIMAL(18,2)) AS Average_Credit_Limit,

    CAST(AVG(CAST(AGE AS DECIMAL(10,2)))
        AS DECIMAL(10,2)) AS Average_Age

FROM [staging].[CreditCardCustomers];
GO

-- VALIDATE FINAL REPORTING VIEW

SELECT *
FROM [analytics].[vw_Final_Reporting_Summary];
GO

/*
============================================================
EXPECTED VALIDATION:
Total Customers = 30,000
Default Customers = 6,636
Non-Default Customers = 23,364
Default Rate = 22.12%

============================================================
END OF REPORTING VIEW
============================================================
*/
