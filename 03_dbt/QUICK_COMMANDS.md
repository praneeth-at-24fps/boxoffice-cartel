# 🎬 BoxOffice CARTEL - dbt Quick Commands

## 📋 Silver Layer Commands

```bash
# Navigate to dbt project
cd D:\forge\boxoffice-cartel\03_dbt\boxoffice_cartel

# Install packages
dbt deps

# Test connection
dbt debug

# Run Silver layer
dbt run --select stg_movies

# Test Silver layer
dbt test --select stg_movies

# View compiled SQL
dbt compile --select stg_movies

# Generate documentation
dbt docs generate
dbt docs serve
```

---

## 🎯 Expected Results

### After `dbt run --select stg_movies`:
```
✅ Created table: SILVER.STG_MOVIES
✅ ~45,000 rows
✅ Data cleaned and typed correctly
```

### After `dbt test --select stg_movies`:
```
✅ All tests passed
✅ Data quality validated
```

---

## 📊 Verify in Snowflake

```sql
-- Row count
SELECT COUNT(*) FROM SILVER.STG_MOVIES;

-- Sample data
SELECT * FROM SILVER.STG_MOVIES LIMIT 10;

-- Check data types
DESC TABLE SILVER.STG_MOVIES;

-- Language distribution
SELECT language, COUNT(*) 
FROM SILVER.STG_MOVIES 
GROUP BY language 
ORDER BY COUNT(*) DESC;
```

---

**Start with: `dbt deps` then `dbt run --select stg_movies`** 🚀
