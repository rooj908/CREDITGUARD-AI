/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 21_bill_payment_comparison.sql
============================================================

ANALYSIS:
TOTAL BILL VS TOTAL PAYMENT COMPARISON

PURPOSE:
Compare six-month total payments against six-month
total bills and calculate historical default rates
across payment-to-bill ratio groups.

FORMULA:
Payment-to-Bill Ratio =
(Total Payments / Total Bills) * 100

OUTPUT:
- Payment_Ratio_Group
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
Negative and zero bill totals are handled separately.
This is descriptive analysis, not a lending decision rule.

============================================================
*/

USE [CREDITGUARD_AI];
GO

WITH Customer_Totals AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        BILL_AMT1 + BILL_AMT2 + BILL_AMT3 +
        BILL_AMT4 + BILL_AMT5 + BILL_AMT6
        AS Total_Bill_Amount,

        PAY_AMT1 + PAY_AMT2 + PAY_AMT3 +
        PAY_AMT4 + PAY_AMT5 + PAY_AMT6
        AS Total_Payment_Amount

    FROM [staging].[CreditCardCustomers]
),
Payment_Ratios AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,
        Total_Bill_Amount,
        Total_Payment_Amount,

        CASE
            WHEN Total_Bill_Amount <= 0 THEN NULL
            ELSE
                (Total_Payment_Amount * 100.0) /
                Total_Bill_Amount
        END AS Payment_To_Bill_Ratio

    FROM Customer_Totals
),
Ratio_Groups AS
(
    SELECT
        ID,
        DEFAULT_NEXT_MONTH,

        CASE
            WHEN Total_Bill_Amount <= 0
                THEN '1. Zero or Negative Bill'
            WHEN Payment_To_Bill_Ratio <= 10
                THEN '2. Up to 10%'
            WHEN Payment_To_Bill_Ratio <= 30
                THEN '3. 10-30%'
            WHEN Payment_To_Bill_Ratio <= 60
                THEN '4. 30-60%'
            WHEN Payment_To_Bill_Ratio <= 100
                THEN '5. 60-100%'
            ELSE '6. Above 100%'
        END AS Payment_Ratio_Group

    FROM Payment_Ratios
)
SELECT
    Payment_Ratio_Group,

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

FROM Ratio_Groups

GROUP BY Payment_Ratio_Group

ORDER BY Payment_Ratio_Group;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
