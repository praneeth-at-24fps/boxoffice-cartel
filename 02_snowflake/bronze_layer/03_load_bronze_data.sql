-- ============================================================================
-- BoxOffice CARTEL - Load Bronze Data (FIXED)
-- All columns as VARCHAR to handle dirty data
-- ============================================================================

USE DATABASE BOXOFFICE_CARTEL;
USE SCHEMA BRONZE;
USE WAREHOUSE CARTEL_WH;

-- ============================================================================
-- STEP 1: Create File Format
-- ============================================================================

CREATE OR REPLACE FILE FORMAT BRONZE.CSV_FORMAT
    TYPE = 'CSV'
    FIELD_DELIMITER = ','
    RECORD_DELIMITER = '\n'
    SKIP_HEADER = 1
    FIELD_OPTIONALLY_ENCLOSED_BY = '"'
    TRIM_SPACE = TRUE
    ERROR_ON_COLUMN_COUNT_MISMATCH = FALSE
    NULL_IF = ('NULL', 'null', '', 'NA', '-')
    EMPTY_FIELD_AS_NULL = TRUE
    ENCODING = 'UTF8';

-- ============================================================================
-- STEP 2: Create Stage
-- ============================================================================

CREATE OR REPLACE STAGE BRONZE.INDIAN_CINEMA_STAGE
    FILE_FORMAT = BRONZE.CSV_FORMAT;

-- ============================================================================
-- STEP 3: Load Data (UI Method - RECOMMENDED)
-- ============================================================================

/*
EASIEST METHOD - Use Snowflake UI:

1. Go to: Data > Databases > BOXOFFICE_CARTEL > BRONZE > Tables > INDIAN_MOVIES_RAW
2. Click "Load Data"
3. Upload: D:\forge\boxoffice-cartel\01_raw_data\indian_cinema_complete.csv
4. Settings:
   - File Format: CSV
   - Skip Header: Yes
   - Delimiter: Comma
   - Enclosed by: "
   - On Error: Continue
5. Click "Load"

This will now work because all columns are VARCHAR!
*/

-- ============================================================================
-- STEP 4: Alternative - Load via Stage
-- ============================================================================

-- After uploading file to stage via UI or SnowSQL:
-- LIST @BRONZE.INDIAN_CINEMA_STAGE;

COPY INTO BRONZE.INDIAN_MOVIES_RAW (
    ID,
    MOVIE_NAME,
    YEAR,
    TIMING_MIN,
    RATING,
    VOTES,
    GENRE,
    LANGUAGE
)
FROM @BRONZE.INDIAN_CINEMA_STAGE
FILE_FORMAT = BRONZE.CSV_FORMAT
ON_ERROR = 'CONTINUE';

-- ============================================================================
-- STEP 5: Verify Load
-- ============================================================================

-- Check row count
SELECT COUNT(*) AS TOTAL_ROWS FROM BRONZE.INDIAN_MOVIES_RAW;
-- Expected: ~45,372

-- Check sample data
SELECT * FROM BRONZE.INDIAN_MOVIES_RAW LIMIT 10;

-- Check for problematic YEAR values
SELECT 
    YEAR,
    COUNT(*) AS COUNT
FROM BRONZE.INDIAN_MOVIES_RAW
WHERE YEAR LIKE '%Video%' OR YEAR LIKE '%TV%'
GROUP BY YEAR
ORDER BY COUNT DESC;

-- Check language distribution
SELECT 
    LANGUAGE,
    COUNT(*) AS MOVIE_COUNT
FROM BRONZE.INDIAN_MOVIES_RAW
GROUP BY LANGUAGE
ORDER BY MOVIE_COUNT DESC
LIMIT 10;

-- Check for missing values (stored as NULL or '-')
SELECT 
    COUNT(*) AS TOTAL_MOVIES,
    SUM(CASE WHEN RATING IS NULL OR RATING = '-' THEN 1 ELSE 0 END) AS MISSING_RATING,
    SUM(CASE WHEN VOTES IS NULL OR VOTES = '-' THEN 1 ELSE 0 END) AS MISSING_VOTES,
    SUM(CASE WHEN YEAR LIKE '%Video%' THEN 1 ELSE 0 END) AS VIDEO_RELEASES
FROM BRONZE.INDIAN_MOVIES_RAW;

-- ============================================================================
-- Data Quality Summary
-- ============================================================================

SELECT 
    'Data loaded successfully!' AS STATUS,
    'All columns are VARCHAR - cleaning will happen in dbt Silver layer' AS NOTE,
    'Issues like "2018 Video" in YEAR column will be cleaned in transformation' AS NEXT_STEP;

-- ============================================================================
-- What's in Bronze Layer?
-- ============================================================================
/*
Bronze layer contains RAW data exactly as it appears in the CSV:
- YEAR: "2018 Video", "2017 Video", "2020", etc. (mixed)
- RATING: "7.5", "-", NULL (mixed)
- VOTES: "1,234", "-", NULL (mixed)
- All stored as VARCHAR

Silver layer (dbt) will:
- Extract numeric year from "2018 Video" → 2018
- Convert RATING to FLOAT, handle "-" as NULL
- Convert VOTES to INTEGER, handle "-" as NULL
- Clean and standardize all data
*/
