/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 11_top_10_credit_limits.sql
============================================================

ANALYSIS: TOP 10 CREDIT LIMIT RECORDS

PURPOSE:
Identify the 10 records with the highest credit limits.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Customer_ID
- Credit_Limit
- Age
- Default_Status

NOTE:
Customer IDs are dataset identifiers, not real-world identities.
This query is for descriptive analysis only.
Credit limit does not establish creditworthiness.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT TOP 10
    ID AS Customer_ID,
    LIMIT_BAL AS Credit_Limit,
    AGE AS Age,
    DEFAULT_NEXT_MONTH AS Default_Status
FROM [staging].[CreditCardCustomers]
ORDER BY
    LIMIT_BAL DESC,
    ID ASC;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
