/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL FINAL VALIDATION
FILE: 30_final_database_validation.sql
============================================================

PURPOSE:
Perform final validation of the CREDITGUARD_AI database
before moving to the next project phase.

VALIDATION:
1. Staging record count
2. Unique customer count
3. Default and non-default counts
4. Default percentage
5. Analytics view availability
6. Analytics view record count

SOURCE:
staging.CreditCardCustomers

EXPECTED:
Total Records = 30,000
Unique Customers = 30,000
Default Customers = 6,636
Non-Default Customers = 23,364
Default Rate = 22.12%

============================================================
*/

USE [CREDITGUARD_AI];
GO

-- CHECK 1: FINAL DATA VALIDATION

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT ID) AS Unique_Customers,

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
        END) / COUNT(*) AS DECIMAL(10,2)
    ) AS Default_Rate_Percentage

FROM [staging].[CreditCardCustomers];
GO

-- CHECK 2: ANALYTICS VIEW AVAILABILITY

SELECT
    SCHEMA_NAME(schema_id) AS Schema_Name,
    name AS View_Name,
    create_date AS Created_Date,
    modify_date AS Modified_Date

FROM sys.views

WHERE schema_id = SCHEMA_ID('analytics')

ORDER BY name;
GO

-- CHECK 3: CUSTOMER ANALYTICS VIEW RECORD COUNT

SELECT
    COUNT(*) AS Customer_Analytics_Records
FROM [analytics].[vw_Customer_Analytics];
GO

-- CHECK 4: FINAL REPORTING SUMMARY VIEW

SELECT *
FROM [analytics].[vw_Final_Reporting_Summary];
GO

/*
============================================================
END OF FINAL SQL VALIDATION
============================================================
*/
