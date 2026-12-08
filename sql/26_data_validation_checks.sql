/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL DATA VALIDATION
FILE: 26_data_validation_checks.sql
============================================================

ANALYSIS:
DATA QUALITY AND VALIDATION CHECKS

PURPOSE:
Validate the imported dataset for:
1. Total records
2. Unique customer IDs
3. Duplicate IDs
4. Missing values
5. Invalid target values
6. Invalid credit limits
7. Invalid ages
8. Invalid gender codes
9. Invalid education codes
10. Invalid marriage codes

SOURCE:
staging.CreditCardCustomers

EXPECTED:
Total records = 30,000
Unique IDs = 30,000
Duplicate IDs = 0
Missing values = 0

NOTE:
Unknown education and marriage codes are reported separately.
They are not automatically treated as errors or deleted.

============================================================
*/

USE [CREDITGUARD_AI];
GO

-- CHECK 1: RECORD COUNTS

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT ID) AS Unique_Customers,
    COUNT(*) - COUNT(DISTINCT ID) AS Duplicate_ID_Count
FROM [staging].[CreditCardCustomers];
GO

-- CHECK 2: MISSING VALUES

SELECT
    SUM(CASE WHEN LIMIT_BAL IS NULL THEN 1 ELSE 0 END) AS Missing_LIMIT_BAL,
    SUM(CASE WHEN SEX IS NULL THEN 1 ELSE 0 END) AS Missing_SEX,
    SUM(CASE WHEN EDUCATION IS NULL THEN 1 ELSE 0 END) AS Missing_EDUCATION,
    SUM(CASE WHEN MARRIAGE IS NULL THEN 1 ELSE 0 END) AS Missing_MARRIAGE,
    SUM(CASE WHEN AGE IS NULL THEN 1 ELSE 0 END) AS Missing_AGE,
    SUM(CASE WHEN DEFAULT_NEXT_MONTH IS NULL THEN 1 ELSE 0 END) AS Missing_TARGET
FROM [staging].[CreditCardCustomers];
GO

-- CHECK 3: INVALID TARGET VALUES

SELECT COUNT(*) AS Invalid_Target_Count
FROM [staging].[CreditCardCustomers]
WHERE DEFAULT_NEXT_MONTH NOT IN (0, 1)
   OR DEFAULT_NEXT_MONTH IS NULL;
GO

-- CHECK 4: INVALID CREDIT LIMITS

SELECT COUNT(*) AS Invalid_Credit_Limit_Count
FROM [staging].[CreditCardCustomers]
WHERE LIMIT_BAL <= 0
   OR LIMIT_BAL IS NULL;
GO

-- CHECK 5: INVALID AGE VALUES

SELECT COUNT(*) AS Invalid_Age_Count
FROM [staging].[CreditCardCustomers]
WHERE AGE < 18
   OR AGE > 100
   OR AGE IS NULL;
GO

-- CHECK 6: INVALID GENDER CODES

SELECT
    SEX,
    COUNT(*) AS Record_Count
FROM [staging].[CreditCardCustomers]
WHERE SEX NOT IN (1, 2)
   OR SEX IS NULL
GROUP BY SEX;
GO

-- CHECK 7: UNKNOWN EDUCATION CODES

SELECT
    EDUCATION,
    COUNT(*) AS Record_Count
FROM [staging].[CreditCardCustomers]
WHERE EDUCATION NOT IN (1, 2, 3, 4)
   OR EDUCATION IS NULL
GROUP BY EDUCATION
ORDER BY EDUCATION;
GO

-- CHECK 8: UNKNOWN MARRIAGE CODES

SELECT
    MARRIAGE,
    COUNT(*) AS Record_Count
FROM [staging].[CreditCardCustomers]
WHERE MARRIAGE NOT IN (1, 2, 3)
   OR MARRIAGE IS NULL
GROUP BY MARRIAGE
ORDER BY MARRIAGE;
GO

/*
============================================================
END OF DATA VALIDATION
============================================================
*/
