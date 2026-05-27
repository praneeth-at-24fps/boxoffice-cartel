-- ============================================================================
-- BoxOffice CARTEL - Bronze Layer Table (FIXED for data issues)
-- Handle text in YEAR column and other data quality issues
-- ============================================================================

USE DATABASE BOXOFFICE_CARTEL;
USE SCHEMA BRONZE;
USE WAREHOUSE CARTEL_WH;

-- Drop existing table
DROP TABLE IF EXISTS BRONZE.INDIAN_MOVIES_RAW;

-- Create Bronze table with VARCHAR for problematic columns
-- We'll clean these in dbt Silver layer
CREATE TABLE BRONZE.INDIAN_MOVIES_RAW (
    -- Source columns - ALL as VARCHAR to handle dirty data
    ID VARCHAR(50) COMMENT 'IMDb movie identifier',
    MOVIE_NAME VARCHAR(500) COMMENT 'Title of the movie',
    YEAR VARCHAR(50) COMMENT 'Release year (may contain text like "2018 Video")',
    TIMING_MIN VARCHAR(50) COMMENT 'Duration (may contain text)',
    RATING VARCHAR(50) COMMENT 'IMDb rating (may contain "-" for missing)',
    VOTES VARCHAR(50) COMMENT 'Number of votes (may contain "-" for missing)',
    GENRE VARCHAR(200) COMMENT 'Movie genre(s)',
    LANGUAGE VARCHAR(50) COMMENT 'Original language',
    
    -- Metadata columns
    _LOADED_AT TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP() COMMENT 'When record was loaded',
    _SOURCE_FILE VARCHAR(200) DEFAULT 'indian_cinema_complete.csv' COMMENT 'Source file name'
)
COMMENT = 'Bronze layer: Raw Indian cinema data - ALL columns as VARCHAR to handle dirty data. Cleaning happens in Silver layer.';

-- Verify table creation
DESC TABLE BRONZE.INDIAN_MOVIES_RAW;

SELECT 'Bronze table created with flexible schema!' AS STATUS;
SELECT 'All columns are VARCHAR - data cleaning will happen in dbt Silver layer' AS NOTE;

-- ============================================================================
-- Why VARCHAR for all columns?
-- ============================================================================
-- The source CSV has data quality issues:
-- - YEAR column: Contains "2018 Video", "2017 Video" instead of just numbers
-- - RATING column: Contains "-" for missing values
-- - VOTES column: Contains "-" for missing values
-- - TIMING_MIN column: May contain text like "5 min"
--
-- Solution: Load everything as VARCHAR in Bronze (raw data as-is)
-- Then clean and convert to proper types in Silver layer using dbt
-- ============================================================================
