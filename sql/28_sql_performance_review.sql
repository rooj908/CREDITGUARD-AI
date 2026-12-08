/*
============================================================
PROJECT: CREDITGUARD AI
MODULE: SQL PERFORMANCE
FILE: 28_sql_performance_review.sql
============================================================

ANALYSIS:
SQL PERFORMANCE AND INDEXING REVIEW

PURPOSE:
1. Inspect existing indexes.
2. Review table size and row count.
3. Check index usage statistics.
4. Review existing primary key index.

SOURCE:
staging.CreditCardCustomers

NOTE:
This file is read-only.
No indexes are created or modified.
Index usage statistics reset after SQL Server restart
or other maintenance events.

============================================================
*/

USE [CREDITGUARD_AI];
GO

-- CHECK 1: TABLE ROW COUNT AND SIZE

EXEC sp_spaceused
    '[staging].[CreditCardCustomers]';
GO

-- CHECK 2: EXISTING INDEXES

SELECT
    I.name AS Index_Name,
    I.type_desc AS Index_Type,
    I.is_primary_key AS Is_Primary_Key,
    I.is_unique AS Is_Unique

FROM sys.indexes AS I

WHERE I.object_id =
    OBJECT_ID('[staging].[CreditCardCustomers]')

ORDER BY I.index_id;
GO

-- CHECK 3: INDEX USAGE STATISTICS

SELECT
    I.name AS Index_Name,
    S.user_seeks AS User_Seeks,
    S.user_scans AS User_Scans,
    S.user_lookups AS User_Lookups,
    S.user_updates AS User_Updates

FROM sys.indexes AS I

LEFT JOIN sys.dm_db_index_usage_stats AS S
    ON I.object_id = S.object_id
    AND I.index_id = S.index_id
    AND S.database_id = DB_ID()

WHERE I.object_id =
    OBJECT_ID('[staging].[CreditCardCustomers]')

ORDER BY I.index_id;
GO

-- CHECK 4: PRIMARY KEY INFORMATION

SELECT
    TC.CONSTRAINT_NAME,
    TC.TABLE_SCHEMA,
    TC.TABLE_NAME,
    KCU.COLUMN_NAME

FROM INFORMATION_SCHEMA.TABLE_CONSTRAINTS AS TC

INNER JOIN INFORMATION_SCHEMA.KEY_COLUMN_USAGE AS KCU
    ON TC.CONSTRAINT_NAME = KCU.CONSTRAINT_NAME

WHERE TC.TABLE_SCHEMA = 'staging'
  AND TC.TABLE_NAME = 'CreditCardCustomers'
  AND TC.CONSTRAINT_TYPE = 'PRIMARY KEY';
GO

/*
============================================================
END OF PERFORMANCE REVIEW
============================================================
*/
