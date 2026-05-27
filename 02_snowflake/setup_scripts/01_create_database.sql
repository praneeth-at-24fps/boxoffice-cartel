-- ============================================================================
-- BoxOffice CARTEL - Snowflake Setup (Bronze Layer Only)
-- Silver & Gold layers will be created by dbt
-- ============================================================================

-- Step 1: Create Database
CREATE DATABASE IF NOT EXISTS BOXOFFICE_CARTEL
    COMMENT = 'Indian Cinema Analytics - 45,372 movies across 19 languages (1913-2024)';

USE DATABASE BOXOFFICE_CARTEL;

-- Step 2: Create Bronze Schema ONLY
-- Silver and Gold schemas will be created by dbt
CREATE SCHEMA IF NOT EXISTS BRONZE
    COMMENT = 'Raw data layer - Direct CSV imports';

-- Step 3: Create Warehouse
CREATE WAREHOUSE IF NOT EXISTS CARTEL_WH
    WAREHOUSE_SIZE = 'XSMALL'
    AUTO_SUSPEND = 60
    AUTO_RESUME = TRUE
    INITIALLY_SUSPENDED = TRUE
    COMMENT = 'Warehouse for BoxOffice CARTEL analytics';

USE WAREHOUSE CARTEL_WH;

-- Step 4: Verify Setup
SELECT 'Database setup complete!' AS STATUS;
SELECT CURRENT_DATABASE() AS DATABASE_NAME;
SELECT CURRENT_WAREHOUSE() AS WAREHOUSE_NAME;

-- Show schemas
SHOW SCHEMAS IN DATABASE BOXOFFICE_CARTEL;

-- ============================================================================
-- Architecture:
-- - BRONZE schema: Created in Snowflake (raw data)
-- - SILVER schema: Will be created by dbt (cleaned data)
-- - GOLD schema: Will be created by dbt (analytics views)
-- ============================================================================

SELECT 'Next: Run 02_create_bronze_tables.sql' AS NEXT_STEP;
