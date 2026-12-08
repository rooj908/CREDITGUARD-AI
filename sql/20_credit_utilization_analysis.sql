/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 20_credit_utilization_analysis.sql
============================================================

ANALYSIS:
CREDIT UTILIZATION ANALYSIS

PURPOSE:
Calculate the latest bill amount as a percentage
of the customer's available credit limit.

FORMULA:
Credit Utilization =
(BILL_AMT1 / LIMIT_BAL) * 100

OUTPUT:
- Utilization_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
Negative bill amounts are retained.
Utilization above 100% is possible in the source data.
This is descriptive historical analysis, not a lending rule.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Utilization_Data AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CAST(
            (BILL_AMT1 * 100.0) / NULLIF(LIMIT_BAL, 0)
            AS DECIMAL(10,2)
        ) AS Credit_Utilization

    FROM [staging].[CreditCardCustomers]
),
Utilization_Groups AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,
        Credit_Utilization,

        CASE
            WHEN Credit_Utilization < 0 THEN '1. Negative'
            WHEN Credit_Utilization = 0 THEN '2. Zero'
            WHEN Credit_Utilization <= 30 THEN '3. 1-30%'
            WHEN Credit_Utilization <= 60 THEN '4. 31-60%'
            WHEN Credit_Utilization <= 90 THEN '5. 61-90%'
            WHEN Credit_Utilization <= 100 THEN '6. 91-100%'
            ELSE '7. Above 100%'
        END AS Utilization_Group

    FROM Utilization_Data
)
SELECT
    Utilization_Group,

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

FROM Utilization_Groups

GROUP BY Utilization_Group

ORDER BY Utilization_Group;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
