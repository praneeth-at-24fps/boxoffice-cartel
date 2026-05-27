# 🎬 BoxOffice CARTEL - Snowflake Bronze Layer Setup

## 📋 Overview

Snowflake handles **ONLY the Bronze layer** (raw data storage).  
Silver and Gold layers will be created using **dbt**.

---

## 🏗️ Architecture

```
Snowflake (Bronze Layer)
└── BOXOFFICE_CARTEL Database
    └── BRONZE Schema
        └── INDIAN_MOVIES_RAW (45,372 movies)

dbt (Silver & Gold Layers)
├── SILVER Schema
│   └── STG_MOVIES (cleaned data)
└── GOLD Schema
    └── Analytics views & fact tables
```

---

## 🚀 Snowflake Setup (3 Steps)

### **Step 1: Create Database & Bronze Schema** (1 min)

**File:** `02_snowflake/setup_scripts/01_create_database.sql`

**What it does:**
- Creates `BOXOFFICE_CARTEL` database
- Creates `BRONZE` schema
- Creates `CARTEL_WH` warehouse (XSMALL)

**Run in Snowflake:**
1. Log into Snowflake
2. Open Worksheets → New Worksheet
3. Copy and run the script

**Expected Output:**
```
STATUS: Database setup complete!
DATABASE_NAME: BOXOFFICE_CARTEL
WAREHOUSE_NAME: CARTEL_WH
```

---

### **Step 2: Create Bronze Table** (1 min)

**File:** `02_snowflake/bronze_layer/02_create_bronze_tables.sql`

**What it does:**
- Creates `BRONZE.INDIAN_MOVIES_RAW` table
- Defines schema matching CSV structure
- Adds metadata columns (_LOADED_AT, _SOURCE_FILE)

**Expected Output:**
```
STATUS: Bronze table created successfully!
NEXT_STEP: Load data, then use dbt for Silver/Gold transformations
```

---

### **Step 3: Load Data** (5-10 min)

**File:** `02_snowflake/bronze_layer/03_load_bronze_data.sql`

**Option A: Manual Upload (Recommended)**

1. In Snowflake UI, navigate to:
   - Data → Databases → BOXOFFICE_CARTEL → BRONZE → Tables → INDIAN_MOVIES_RAW
2. Click **"Load Data"**
3. Upload: `D:\forge\boxoffice-cartel\01_raw_data\indian_cinema_complete.csv`
4. Settings:
   - File Format: **CSV**
   - Skip Header: **Yes** ✅
   - Delimiter: **Comma**
   - Enclosed by: **Double quotes**
5. Click **"Load"**

**Option B: Using Stage (Advanced)**
- Follow instructions in `03_load_bronze_data.sql`

**Verify:**
```sql
SELECT COUNT(*) FROM BRONZE.INDIAN_MOVIES_RAW;
-- Expected: ~45,372 rows

SELECT LANGUAGE, COUNT(*) AS COUNT
FROM BRONZE.INDIAN_MOVIES_RAW
GROUP BY LANGUAGE
ORDER BY COUNT DESC
LIMIT 10;
```

---

## ✅ Verification Checklist

After completing all steps:

```sql
-- 1. Check database exists
SHOW DATABASES LIKE 'BOXOFFICE_CARTEL';

-- 2. Check Bronze schema exists
SHOW SCHEMAS IN DATABASE BOXOFFICE_CARTEL;

-- 3. Check table exists
SHOW TABLES IN SCHEMA BRONZE;

-- 4. Check row count
SELECT COUNT(*) FROM BRONZE.INDIAN_MOVIES_RAW;
-- Expected: ~45,372

-- 5. Check data sample
SELECT * FROM BRONZE.INDIAN_MOVIES_RAW LIMIT 10;

-- 6. Check language distribution
SELECT 
    LANGUAGE,
    COUNT(*) AS MOVIE_COUNT,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 2) AS PERCENTAGE
FROM BRONZE.INDIAN_MOVIES_RAW
GROUP BY LANGUAGE
ORDER BY MOVIE_COUNT DESC;
```

---

## 📊 Expected Results

| Metric | Value |
|--------|-------|
| Total Movies | ~45,372 |
| Languages | 19 |
| Year Range | 1913-2024 |
| Top Language | Hindi (~13,529 movies, 29.8%) |

---

## 🎯 Next Steps

Once Bronze layer is complete:

1. ✅ **Snowflake Bronze Layer Complete**
2. 🔄 **Next: Set up dbt project** for Silver & Gold layers
3. 📊 **Then: Build Power BI dashboard**

---

## 💰 Cost Optimization

- **Warehouse**: XSMALL (cheapest option)
- **Auto-suspend**: 60 seconds
- **Estimated cost**: ~$1-2 for setup

---

## 🔧 Troubleshooting

### Issue: "Warehouse suspended"
```sql
USE WAREHOUSE CARTEL_WH;
ALTER WAREHOUSE CARTEL_WH RESUME;
```

### Issue: "File upload failed"
- Verify CSV path is correct
- Check file is UTF-8 encoded
- Ensure no special characters in filename

### Issue: "Row count mismatch"
- Verify "Skip Header" is enabled
- Check for duplicate headers in CSV

---

## 📁 Snowflake Folder Structure

```
02_snowflake/
├── setup_scripts/
│   └── 01_create_database.sql       ← Step 1
│
└── bronze_layer/
    ├── 02_create_bronze_tables.sql  ← Step 2
    └── 03_load_bronze_data.sql      ← Step 3
```

**Clean and simple!** ✨

---

## ⏱️ Total Time: ~10-15 minutes

**Ready to proceed with dbt setup after this!** 🚀
