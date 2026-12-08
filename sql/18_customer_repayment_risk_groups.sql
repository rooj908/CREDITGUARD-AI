/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 18_customer_repayment_risk_groups.sql
============================================================

ANALYSIS:
CUSTOMER REPAYMENT DELAY GROUPS

PURPOSE:
Classify historical records into groups based on the
maximum positive repayment delay across six months.

GROUPS:
1. No Positive Delay
2. 1-2 Months Maximum Delay
3. 3-4 Months Maximum Delay
4. 5+ Months Maximum Delay

OUTPUT:
- Repayment_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
This is a descriptive grouping, not a validated risk score
or an individual lending recommendation.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Delay AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CASE
            WHEN PAY_0 > PAY_2
             AND PAY_0 > PAY_3
             AND PAY_0 > PAY_4
             AND PAY_0 > PAY_5
             AND PAY_0 > PAY_6 THEN PAY_0
            WHEN PAY_2 > PAY_3
             AND PAY_2 > PAY_4
             AND PAY_2 > PAY_5
             AND PAY_2 > PAY_6 THEN PAY_2
            WHEN PAY_3 > PAY_4
             AND PAY_3 > PAY_5
             AND PAY_3 > PAY_6 THEN PAY_3
            WHEN PAY_4 > PAY_5
             AND PAY_4 > PAY_6 THEN PAY_4
            WHEN PAY_5 > PAY_6 THEN PAY_5
            ELSE PAY_6
        END AS Maximum_Repayment_Status

    FROM [staging].[CreditCardCustomers]
),
Risk_Groups AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CASE
            WHEN Maximum_Repayment_Status <= 0
                THEN '1. No Positive Delay'
            WHEN Maximum_Repayment_Status <= 2
                THEN '2. 1-2 Months Maximum Delay'
            WHEN Maximum_Repayment_Status <= 4
                THEN '3. 3-4 Months Maximum Delay'
            ELSE '4. 5+ Months Maximum Delay'
        END AS Repayment_Group

    FROM Customer_Delay
)
SELECT
    Repayment_Group,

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

FROM Risk_Groups

GROUP BY Repayment_Group

ORDER BY Repayment_Group;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
