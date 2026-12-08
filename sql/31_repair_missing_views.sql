/*
PROJECT: CREDITGUARD AI
FILE: 31_repair_missing_views.sql
PURPOSE: Create two missing analytics views.
*/

USE [CREDITGUARD_AI];
GO

-- VIEW 1: CUSTOMER ANALYTICS

CREATE OR ALTER VIEW [analytics].[vw_Customer_Analytics]
AS
SELECT
    C.ID,
    C.LIMIT_BAL,
    C.AGE,

    C.BILL_AMT1 + C.BILL_AMT2 + C.BILL_AMT3 +
    C.BILL_AMT4 + C.BILL_AMT5 + C.BILL_AMT6
        AS Total_Bill_Amount,

    C.PAY_AMT1 + C.PAY_AMT2 + C.PAY_AMT3 +
    C.PAY_AMT4 + C.PAY_AMT5 + C.PAY_AMT6
        AS Total_Payment_Amount,

    R.Delayed_Repayment_Months,
    R.Maximum_Repayment_Status,
    C.DEFAULT_NEXT_MONTH AS Default_Status

FROM [staging].[CreditCardCustomers] AS C

CROSS APPLY
(
    SELECT
        SUM(CASE WHEN V.Status > 0 THEN 1 ELSE 0 END)
            AS Delayed_Repayment_Months,
        MAX(V.Status) AS Maximum_Repayment_Status
    FROM (VALUES
        (C.PAY_0),
        (C.PAY_2),
        (C.PAY_3),
        (C.PAY_4),
        (C.PAY_5),
        (C.PAY_6)
    ) AS V(Status)
) AS R;
GO

-- VIEW 2: FINAL REPORTING SUMMARY

CREATE OR ALTER VIEW [analytics].[vw_Final_Reporting_Summary]
AS
SELECT
    COUNT(*) AS Total_Customers,

    SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1
        THEN 1 ELSE 0 END) AS Default_Customers,

    SUM(CASE WHEN DEFAULT_NEXT_MONTH = 0
        THEN 1 ELSE 0 END) AS Non_Default_Customers,

    CAST(
        100.0 * SUM(CASE WHEN DEFAULT_NEXT_MONTH = 1
            THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0)
        AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage,

    CAST(
        100.0 * SUM(CASE WHEN DEFAULT_NEXT_MONTH = 0
            THEN 1 ELSE 0 END) / NULLIF(COUNT(*), 0)
        AS DECIMAL(10,2)
    ) AS Non_Default_Rate_Percentage,

    CAST(AVG(CAST(LIMIT_BAL AS DECIMAL(18,2)))
        AS DECIMAL(18,2)) AS Average_Credit_Limit,

    CAST(AVG(CAST(AGE AS DECIMAL(10,2)))
        AS DECIMAL(10,2)) AS Average_Age

FROM [staging].[CreditCardCustomers];
GO

-- VERIFY BOTH VIEWS

SELECT
    name AS View_Name
FROM sys.views
WHERE schema_id = SCHEMA_ID('analytics')
AND name IN (
    'vw_Customer_Analytics',
    'vw_Final_Reporting_Summary'
);
GO

SELECT COUNT(*) AS Customer_Analytics_Records
FROM [analytics].[vw_Customer_Analytics];
GO

SELECT *
FROM [analytics].[vw_Final_Reporting_Summary];
GO
