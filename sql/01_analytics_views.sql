/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 01_analytics_views.sql
============================================================

PROJECT DESCRIPTION:
Credit Default Risk Analysis using historical credit card
customer data from the UCI Default of Credit Card Clients
dataset (Taiwan, 2005).

DATABASE:
CREDITGUARD_AI

SCHEMAS:
staging   = Imported original dataset
analytics = SQL analytical views

SOURCE TABLE:
staging.CreditCardCustomers

TOTAL SOURCE RECORDS:
30,000

PURPOSE:
Create reusable SQL views for credit default analysis.

============================================================
VIEW 01: CUSTOMER DEFAULT SUMMARY
============================================================

OBJECT:
analytics.vw_Customer_Default_Summary

PURPOSE:
Provides overall customer statistics:
- Total customers
- Default customers
- Non-default customers
- Overall default percentage

EXPECTED RESULTS:
Total Customers:       30000
Default Customers:      6636
Non-Default Customers: 23364
Default Rate:           22.12%

============================================================
*/

USE [CREDITGUARD_AI];
GO

DROP VIEW IF EXISTS [analytics].[vw_Customer_Default_Summary];
GO

CREATE VIEW [analytics].[vw_Customer_Default_Summary]
AS
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1 THEN 1 ELSE 0 END)
        AS Default_Customers,
    SUM(CASE WHEN DEFAULT_NEXT_MONTH = 0 THEN 1 ELSE 0 END)
        AS Non_Default_Customers,
    CAST(
        100.0 * SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1 THEN 1 ELSE 0 END)
        / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage
FROM [staging].[CreditCardCustomers];
GO

/*
============================================================
VIEW 02: REPAYMENT DEFAULT ANALYSIS
============================================================

OBJECT:
analytics.vw_Repayment_Default_Analysis

PURPOSE:
Analyzes customer default rates according to the most recent
repayment status (PAY_0).

OUTPUT COLUMNS:
- Repayment_Status
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

INTERPRETATION:
Higher positive PAY_0 values generally indicate more months
of repayment delay.

Special codes -2, -1 and 0 are retained as separate categories.

IMPORTANT:
Small groups may show unstable default percentages.
Results describe historical associations, not causation.

============================================================
*/

DROP VIEW IF EXISTS [analytics].[vw_Repayment_Default_Analysis];
GO

CREATE VIEW [analytics].[vw_Repayment_Default_Analysis]
AS
SELECT
    PAY_0 AS Repayment_Status,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1 THEN 1 ELSE 0 END)
        AS Default_Customers,
    CAST(
        SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1 THEN 1 ELSE 0 END)
        * 100.0 / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage
FROM [staging].[CreditCardCustomers]
GROUP BY PAY_0;
GO

/*
============================================================
VALIDATION QUERIES
============================================================

These queries verify that both analytical views return
the expected results.

============================================================
*/

-- Validation 01: Overall Customer Default Summary

SELECT *
FROM [analytics].[vw_Customer_Default_Summary];
GO

-- Validation 02: Default Analysis by Repayment Status

SELECT *
FROM [analytics].[vw_Repayment_Default_Analysis]
ORDER BY Repayment_Status;
GO

/*
============================================================
END OF FILE
CREDITGUARD AI | SQL ANALYTICS
============================================================
*/
