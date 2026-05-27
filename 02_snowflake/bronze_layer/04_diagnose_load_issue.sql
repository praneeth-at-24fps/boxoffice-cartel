-- ============================================================================
-- BoxOffice CARTEL - Data Load Diagnostics
-- Run this to diagnose why 0 rows loaded
-- ============================================================================

USE DATABASE BOXOFFICE_CARTEL;
USE SCHEMA BRONZE;
USE WAREHOUSE CARTEL_WH;

-- ============================================================================
-- DIAGNOSTIC 1: Check if table exists and is empty
-- ============================================================================

SELECT 'Checking table...' AS STEP;

SELECT COUNT(*) AS CURRENT_ROW_COUNT 
FROM BRONZE.INDIAN_MOVIES_RAW;

DESC TABLE BRONZE.INDIAN_MOVIES_RAW;

-- ============================================================================
-- DIAGNOSTIC 2: Check if stage exists
-- ============================================================================

SELECT 'Checking stage...' AS STEP;

SHOW STAGES IN SCHEMA BRONZE;

-- ============================================================================
-- DIAGNOSTIC 3: Check if file is in stage
-- ============================================================================

SELECT 'Checking files in stage...' AS STEP;

LIST @BRONZE.INDIAN_CINEMA_STAGE;

-- If this returns empty, the file was NOT uploaded to the stage
-- Solution: Upload file via Snowflake UI

-- ============================================================================
-- DIAGNOSTIC 4: Check file format
-- ============================================================================

SELECT 'Checking file format...' AS STEP;

SHOW FILE FORMATS IN SCHEMA BRONZE;

DESC FILE FORMAT BRONZE.CSV_FORMAT;

-- ============================================================================
-- DIAGNOSTIC 5: Check recent COPY operations
-- ============================================================================

SELECT 'Checking copy history...' AS STEP;

SELECT 
    FILE_NAME,
    STATUS,
    ROWS_PARSED,
    ROWS_LOADED,
    ERROR_COUNT,
    FIRST_ERROR,
    FIRST_ERROR_LINE,
    FIRST_ERROR_CHARACTER,
    FIRST_ERROR_COLUMN_NAME
FROM TABLE(INFORMATION_SCHEMA.COPY_HISTORY(
    TABLE_NAME => 'INDIAN_MOVIES_RAW',
    START_TIME => DATEADD(HOURS, -24, CURRENT_TIMESTAMP())
))
ORDER BY LAST_LOAD_TIME DESC
LIMIT 10;

-- ============================================================================
-- DIAGNOSTIC 6: Test file format with sample
-- ============================================================================

SELECT 'Testing file format...' AS STEP;

-- This will show you what Snowflake sees in your file
SELECT 
    $1 AS COL1_ID,
    $2 AS COL2_MOVIE_NAME,
    $3 AS COL3_YEAR,
    $4 AS COL4_TIMING,
    $5 AS COL5_RATING,
    $6 AS COL6_VOTES,
    $7 AS COL7_GENRE,
    $8 AS COL8_LANGUAGE
FROM @BRONZE.INDIAN_CINEMA_STAGE
(FILE_FORMAT => BRONZE.CSV_FORMAT)
LIMIT 5;

-- If this returns data, your file format is correct
-- If this returns empty, file is not in stage or format is wrong

-- ============================================================================
-- SOLUTION SUMMARY
-- ============================================================================

SELECT '
╔════════════════════════════════════════════════════════════════╗
║                    TROUBLESHOOTING SUMMARY                      ║
╠════════════════════════════════════════════════════════════════╣
║                                                                 ║
║  MOST COMMON ISSUE: File not uploaded to stage                 ║
║                                                                 ║
║  EASIEST SOLUTION:                                              ║
║  1. Go to Snowflake UI                                          ║
║  2. Navigate to: Data > Databases > BOXOFFICE_CARTEL >         ║
║     BRONZE > Tables > INDIAN_MOVIES_RAW                         ║
║  3. Click "Load Data" button                                    ║
║  4. Upload CSV directly (bypasses stage)                        ║
║  5. Configure: CSV, Skip Header, Comma delimiter                ║
║  6. Click Load                                                  ║
║                                                                 ║
║  This method is MUCH easier and more reliable!                  ║
║                                                                 ║
╚════════════════════════════════════════════════════════════════╝
' AS SOLUTION;
