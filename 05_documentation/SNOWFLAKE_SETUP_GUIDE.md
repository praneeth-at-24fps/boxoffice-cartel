# 🎬 BoxOffice CARTEL - Phase 2: Snowflake Setup Guide

## 📋 Overview

This guide will help you set up the complete Snowflake data warehouse for the BoxOffice CARTEL project.

---

## 🎯 What You'll Build

```
BOXOFFICE_CARTEL Database
├── BRONZE Schema (Raw Data)
│   └── INDIAN_MOVIES_RAW (45,372 movies)
│
├── SILVER Schema (Cleaned Data)
│   └── MOVIES_CLEANED (enriched with derived fields)
│
└── GOLD Schema (Analytics Views)
    ├── VW_LANGUAGE_ANALYTICS
    ├── VW_YEARLY_TRENDS
    ├── VW_GENRE_ANALYTICS
    ├── VW_TOP_MOVIES
    ├── VW_LANGUAGE_COMPARISON
    ├── VW_DECADE_PERFORMANCE
    └── VW_MASTER_SUMMARY
```

---

## 📝 Prerequisites

1. **Snowflake Account** (Free trial: https://signup.snowflake.com/)
2. **Data File Ready**: `D:\forge\boxoffice-cartel\01_raw_data\indian_cinema_complete.csv`
3. **SQL Scripts Ready**: All scripts in `02_snowflake/` folder

---

## 🚀 Step-by-Step Setup

### **Step 1: Create Database and Schemas** (5 minutes)

1. Log into your Snowflake account
2. Go to **Worksheets** → **+ New Worksheet**
3. Open and run: `02_snowflake/setup_scripts/01_create_database.sql`
4. Verify output shows:
   - ✅ Database: BOXOFFICE_CARTEL
   - ✅ Schemas: BRONZE, SILVER, GOLD
   - ✅ Warehouse: CARTEL_WH

**Expected Output:**
```
STATUS: Database setup complete!
DATABASE_NAME: BOXOFFICE_CARTEL
WAREHOUSE_NAME: CARTEL_WH
```

---

### **Step 2: Create Bronze Table** (2 minutes)

1. Open and run: `02_snowflake/bronze_layer/02_create_bronze_tables.sql`
2. Verify table `BRONZE.INDIAN_MOVIES_RAW` is created

**Expected Output:**
```
STATUS: Bronze table created successfully!
```

---

### **Step 3: Load Data into Bronze** (10 minutes)

**Option A: Manual Upload (Easiest)**

1. In Snowflake UI, navigate to:
   - **Data** → **Databases** → **BOXOFFICE_CARTEL** → **BRONZE** → **Tables** → **INDIAN_MOVIES_RAW**
2. Click **"Load Data"** button
3. Upload file: `D:\forge\boxoffice-cartel\01_raw_data\indian_cinema_complete.csv`
4. Configure:
   - File Format: **CSV**
   - Header: **Skip first line** ✅
   - Field delimiter: **Comma**
   - Field optionally enclosed by: **Double quotes**
5. Click **"Load"**

**Option B: Using Stage (Advanced)**

1. Open: `02_snowflake/bronze_layer/03_load_bronze_data.sql`
2. Follow the instructions in the script
3. Use SnowSQL to upload file to stage

**Verify Data Load:**
```sql
SELECT COUNT(*) FROM BRONZE.INDIAN_MOVIES_RAW;
-- Expected: ~45,372 rows
```

---

### **Step 4: Create Silver Table** (2 minutes)

1. Open and run: `02_snowflake/silver_layer/04_create_silver_tables.sql`
2. Verify table `SILVER.MOVIES_CLEANED` is created

**Expected Output:**
```
STATUS: Silver table created successfully!
```

---

### **Step 5: Populate Silver Layer** (5 minutes)

1. Open and run: `02_snowflake/silver_layer/05_populate_silver_tables.sql`
2. This script will:
   - Clean and standardize data
   - Add derived fields (decade, era, categories)
   - Add data quality flags
3. Review the summary outputs

**Expected Output:**
```
TOTAL_RECORDS: ~45,372
COMPLETE_RECORDS: ~45,372
AVG_RATING: ~6.2
```

**Language Distribution:**
```
hindi       13,529 (29.8%)
tamil        5,527 (12.2%)
malayalam    5,506 (12.1%)
telugu       4,987 (11.0%)
...
```

---

### **Step 6: Create Gold Views** (3 minutes)

1. Open and run: `02_snowflake/gold_layer/06_create_gold_views.sql`
2. This creates 7 analytics views for Power BI

**Expected Output:**
```
STATUS: Gold layer views created successfully!
```

**Verify Views:**
```sql
SHOW VIEWS IN SCHEMA GOLD;
-- Should show 7 views
```

---

## ✅ Verification Checklist

Run these queries to verify everything is working:

```sql
-- 1. Check total movies
SELECT COUNT(*) FROM BRONZE.INDIAN_MOVIES_RAW;
-- Expected: ~45,372

-- 2. Check Silver data quality
SELECT * FROM SILVER.MOVIES_CLEANED LIMIT 10;

-- 3. Check Gold summary
SELECT * FROM GOLD.VW_MASTER_SUMMARY;

-- 4. Check language analytics
SELECT * FROM GOLD.VW_LANGUAGE_ANALYTICS LIMIT 10;

-- 5. Check yearly trends
SELECT * FROM GOLD.VW_YEARLY_TRENDS 
WHERE RELEASE_YEAR >= 2020
ORDER BY RELEASE_YEAR DESC;
```

---

## 📊 Gold Layer Views Explained

| View Name | Purpose | Use Case |
|-----------|---------|----------|
| `VW_LANGUAGE_ANALYTICS` | Language-wise statistics | Compare regional industries |
| `VW_YEARLY_TRENDS` | Year-over-year trends | Track industry growth |
| `VW_GENRE_ANALYTICS` | Genre performance | Understand content preferences |
| `VW_TOP_MOVIES` | Highest-rated movies | Showcase best content |
| `VW_LANGUAGE_COMPARISON` | Regional category comparison | North vs South analysis |
| `VW_DECADE_PERFORMANCE` | Decade-wise evolution | Historical trends |
| `VW_MASTER_SUMMARY` | Overall KPIs | Dashboard overview |

---

## 🎯 Next Steps

Once Snowflake setup is complete:

1. ✅ **Phase 2 Complete!** - Snowflake data warehouse ready
2. 🔄 **Phase 3**: Create dbt transformation models (optional)
3. 📊 **Phase 4**: Build Power BI dashboard

---

## 🔧 Troubleshooting

### Issue: "File upload failed"
**Solution:** 
- Check file path is correct
- Ensure CSV is UTF-8 encoded
- Try smaller batch if file is too large

### Issue: "Warehouse suspended"
**Solution:**
```sql
USE WAREHOUSE CARTEL_WH;
ALTER WAREHOUSE CARTEL_WH RESUME;
```

### Issue: "Permission denied"
**Solution:**
- Ensure you have ACCOUNTADMIN or SYSADMIN role
- Grant necessary privileges

### Issue: "Row count mismatch"
**Solution:**
- Check for duplicate headers in CSV
- Verify SKIP_HEADER = 1 in file format

---

## 💰 Cost Optimization

- **Warehouse Size**: XSMALL (cheapest)
- **Auto-Suspend**: 60 seconds
- **Auto-Resume**: Enabled
- **Estimated Cost**: ~$2-5 for entire setup (one-time)

---

## 📞 Support

If you encounter issues:
1. Check Snowflake query history for errors
2. Review data load statistics
3. Verify all prerequisites are met

---

## 🎉 Success Criteria

You've successfully completed Phase 2 when:
- ✅ All 3 schemas created (BRONZE, SILVER, GOLD)
- ✅ Bronze table has ~45,372 rows
- ✅ Silver table populated with cleaned data
- ✅ All 7 Gold views created and queryable
- ✅ Sample queries return expected results

**Ready for Power BI!** 🚀
