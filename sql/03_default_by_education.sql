/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL ANALYTICS
FILE: 03_default_by_education.sql
============================================================

ANALYSIS: DEFAULT RATE BY EDUCATION

PURPOSE:
Analyze historical default rates across education categories.

SOURCE:
staging.CreditCardCustomers

EDUCATION CODES:
1 = Graduate School
2 = University
3 = High School
4 = Others
0, 5, 6 = Unknown / Undocumented codes

OUTPUT:
- Education_Category
- Total_Customers
- Default_Customers
- Default_Rate_Percentage

NOTE:
This is descriptive analysis only.
Education is not recommended as an individual credit
decision feature. Unknown categories are preserved.

============================================================
*/

USE [CREDITGUARD_AI];
GO

SELECT
    CASE
        WHEN EDUCATION = 1 THEN 'Graduate School'
        WHEN EDUCATION = 2 THEN 'University'
        WHEN EDUCATION = 3 THEN 'High School'
        WHEN EDUCATION = 4 THEN 'Others'
        ELSE 'Unknown / Undocumented'
    END AS Education_Category,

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

FROM [staging].[CreditCardCustomers]

GROUP BY
    CASE
        WHEN EDUCATION = 1 THEN 'Graduate School'
        WHEN EDUCATION = 2 THEN 'University'
        WHEN EDUCATION = 3 THEN 'High School'
        WHEN EDUCATION = 4 THEN 'Others'
        ELSE 'Unknown / Undocumented'
    END

ORDER BY Education_Category;
GO

/*
============================================================
END OF ANALYSIS
============================================================
*/
