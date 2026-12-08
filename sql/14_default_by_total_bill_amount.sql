/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 14_default_by_total_bill_amount.sql
============================================================

ANALYSIS:
DEFAULT RATE BY TOTAL SIX-MONTH BILL AMOUNT

PURPOSE:
Group records by combined bill amounts across six months
and calculate the historical default rate in each group.

SOURCE:
staging.CreditCardCustomers

OUTPUT:
- Bill_Amount_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
Bill amounts may include negative values.
No records are removed or modified.
This is descriptive analysis, not a credit decision rule.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Bills AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CAST(
            BILL_AMT1 + BILL_AMT2 + BILL_AMT3 +
            BILL_AMT4 + BILL_AMT5 + BILL_AMT6
            AS DECIMAL(18,2)
        ) AS Total_Bill_Amount

    FROM [staging].[CreditCardCustomers]
),
Bill_Groups AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,
        Total_Bill_Amount,

        CASE
            WHEN Total_Bill_Amount < 0 THEN 'Negative'
            WHEN Total_Bill_Amount = 0 THEN 'Zero'
            WHEN Total_Bill_Amount <= 50000 THEN '1. 1 - 50,000'
            WHEN Total_Bill_Amount <= 100000 THEN '2. 50,001 - 100,000'
            WHEN Total_Bill_Amount <= 300000 THEN '3. 100,001 - 300,000'
            WHEN Total_Bill_Amount <= 500000 THEN '4. 300,001 - 500,000'
            ELSE '5. Above 500,000'
        END AS Bill_Amount_Group

    FROM Customer_Bills
)
SELECT
    Bill_Amount_Group,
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

FROM Bill_Groups

GROUP BY Bill_Amount_Group

ORDER BY Bill_Amount_Group;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
