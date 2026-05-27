# 🚀 BoxOffice CARTEL - Setup Guide

## 📋 Prerequisites

Before you begin, ensure you have:
- ✅ Python 3.8 or higher
- ✅ pip (Python package manager)
- ✅ Internet connection
- ✅ TMDB API account (free)

---

## 🔑 Step 1: Get TMDB API Key

1. **Sign up for TMDB**
   - Go to: https://www.themoviedb.org/signup
   - Create a free account

2. **Request API Key**
   - Log in to your account
   - Go to: https://www.themoviedb.org/settings/api
   - Click "Request an API Key"
   - Choose "Developer" option
   - Fill in the required information
   - Accept the terms and conditions

3. **Copy Your API Key**
   - You'll receive an API Key (v3 auth)
   - Copy this key - you'll need it in Step 3

---

## 📦 Step 2: Install Dependencies

Open your terminal in the project directory and run:

```bash
# Navigate to project directory
cd D:\forge\boxoffice-cartel

# Install required packages
pip install -r requirements.txt
```

**What gets installed:**
- `requests` - HTTP library for API calls
- `pandas` - Data manipulation
- `snowflake-connector-python` - Snowflake connection
- `dbt-core` & `dbt-snowflake` - Data transformation
- `pydantic` - Data validation
- `loguru` - Logging
- `tqdm` - Progress bars

---

## ⚙️ Step 3: Configure API Key

1. **Navigate to config directory:**
   ```bash
   cd data_collection/tmdb_api
   ```

2. **Copy the template:**
   ```bash
   copy config_template.py config.py
   ```

3. **Edit config.py:**
   - Open `config.py` in your text editor
   - Replace `YOUR_API_KEY_HERE` with your actual TMDB API key:
   
   ```python
   TMDB_API_KEY = "your_actual_api_key_here"
   ```

4. **Save the file**

⚠️ **Important:** `config.py` is in `.gitignore` - your API key won't be committed to Git

---

## 🎬 Step 4: Test the Setup

Let's test if everything is working:

```bash
# Go back to project root
cd D:\forge\boxoffice-cartel

# Test Hollywood collector (fetch just 1 year)
python data_collection/tmdb_api/fetch_hollywood.py
```

**Expected output:**
- Progress bars showing data collection
- Log messages indicating successful API calls
- JSON and CSV files in `raw_data/hollywood/`

If you see errors:
- ❌ **"Invalid API key"** → Check your API key in config.py
- ❌ **"Module not found"** → Run `pip install -r requirements.txt` again
- ❌ **"Connection error"** → Check your internet connection

---

## 🚀 Step 5: Run Full Data Collection

Once the test works, run the complete collection:

```bash
# Run master orchestrator (collects all 3 regions)
python scripts/orchestrate_pipeline.py
```

**This will:**
1. ✅ Collect Hollywood movies (1990-2024)
2. ✅ Collect Tollywood movies (1990-2024)
3. ✅ Collect Kollywood movies (1990-2024)
4. ✅ Validate all data
5. ✅ Save as JSON and CSV
6. ✅ Generate validation reports

**Estimated time:** 2-4 hours (depending on API limits and internet speed)

---

## 📊 Step 6: Verify Data Collection

After collection completes, check:

```bash
# Check Hollywood data
dir raw_data\hollywood

# Check Tollywood data
dir raw_data\tollywood

# Check Kollywood data
dir raw_data\kollywood
```

**You should see:**
- `*_complete.csv` - Complete dataset
- `*_complete.json` - Complete dataset (JSON)
- `*_YYYY.json` - Yearly data files
- `validation_report.json` - Data quality report

---

## 🔍 Step 7: Review Validation Reports

Check data quality:

```bash
# View Hollywood validation report
type raw_data\hollywood\validation_report.json
```

**Look for:**
- ✅ `success_rate` > 95%
- ✅ Low number of `invalid_records`
- ⚠️ Review any warnings

---

## 📝 Step 8: Check Logs

Review collection logs:

```bash
# View logs
dir logs

# Read latest log
type logs\master_collection_*.log
```

**Logs contain:**
- API call details
- Validation results
- Error messages
- Summary statistics

---

## 🎯 Next Steps

Once data collection is complete:

1. **Set up Snowflake** (see `docs/SNOWFLAKE_SETUP.md`)
2. **Configure dbt** (see `docs/DBT_SETUP.md`)
3. **Build Power BI Dashboard** (see `docs/POWERBI_SETUP.md`)

---

## 🆘 Troubleshooting

### **Problem: API Rate Limiting**
**Solution:** The scripts have built-in rate limiting (4 requests/second). If you still hit limits, increase `min_request_interval` in `utils/api_helpers.py`

### **Problem: Incomplete Data**
**Solution:** 
- Check `validation_report.json` for details
- Review logs for specific errors
- Re-run specific year collections if needed

### **Problem: Out of Memory**
**Solution:**
- Collect one region at a time
- Reduce `MAX_PAGES_PER_YEAR` in config.py
- Process data in smaller batches

### **Problem: Missing Movies**
**Solution:**
- Adjust `MIN_VOTE_COUNT` in config.py (lower = more movies)
- Check TMDB for data availability in your target language/region

---

## 📞 Support

- **TMDB API Docs:** https://developers.themoviedb.org/3
- **Project Issues:** Check logs and validation reports
- **Questions:** Review `docs/PROJECT_OVERVIEW.md`

---

**Built with 💰 by the BoxOffice CARTEL**

*Controlling the Data. Dominating the Insights.*
