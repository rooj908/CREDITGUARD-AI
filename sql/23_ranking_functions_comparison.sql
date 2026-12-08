/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 23_ranking_functions_comparison.sql
============================================================

ANALYSIS:
ROW_NUMBER VS RANK VS DENSE_RANK

PURPOSE:
Compare three SQL ranking functions using customer
credit limits.

SQL CONCEPTS:
- ROW_NUMBER()
- RANK()
- DENSE_RANK()
- ORDER BY

OUTPUT:
- Customer_ID
- Credit_Limit
- Row_Number
- Credit_Rank
- Dense_Credit_Rank
- Default_Status

NOTE:
This is a technical ranking demonstration.
It is not a customer creditworthiness ranking.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Rankings AS
(
    SELECT
        ID,
        LIMIT_BAL,
        DEFAULT_NEXT_MONTH,

        ROW_NUMBER() OVER
        (
            ORDER BY LIMIT_BAL DESC, ID ASC
        ) AS Row_Number,

        RANK() OVER
        (
            ORDER BY LIMIT_BAL DESC
        ) AS Credit_Rank,

        DENSE_RANK() OVER
        (
            ORDER BY LIMIT_BAL DESC
        ) AS Dense_Credit_Rank

    FROM [staging].[CreditCardCustomers]
)
SELECT TOP 30
    ID AS Customer_ID,
    LIMIT_BAL AS Credit_Limit,
    Row_Number,
    Credit_Rank,
    Dense_Credit_Rank,

    CASE
        WHEN DEFAULT_NEXT_MONTH = 1 THEN 'Default'
        ELSE 'Non-Default'
    END AS Default_Status

FROM Customer_Rankings

ORDER BY Row_Number;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
