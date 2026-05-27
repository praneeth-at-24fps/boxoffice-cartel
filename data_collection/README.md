# 📊 Data Collection Module

This module handles data collection from TMDB API for three regional film industries.

## 🎬 Regions Covered

1. **Hollywood** (English/US) - `fetch_hollywood.py`
2. **Tollywood** (Telugu/IN) - `fetch_tollywood.py`
3. **Kollywood** (Tamil/IN) - `fetch_kollywood.py`

## 📁 Structure

```
data_collection/
├── tmdb_api/              # Regional collectors
│   ├── config_template.py # Configuration template
│   ├── config.py          # Your API config (create this!)
│   ├── fetch_hollywood.py
│   ├── fetch_tollywood.py
│   └── fetch_kollywood.py
├── utils/                 # Helper modules
│   ├── api_helpers.py     # TMDB API client
│   └── data_validator.py  # Data validation
└── logs/                  # Collection logs
```

## 🚀 Quick Start

### 1. Setup Configuration

```bash
# Copy template
copy tmdb_api\config_template.py tmdb_api\config.py

# Edit config.py and add your TMDB API key
```

### 2. Run Individual Collectors

```bash
# Hollywood only
python tmdb_api/fetch_hollywood.py

# Tollywood only
python tmdb_api/fetch_tollywood.py

# Kollywood only
python tmdb_api/fetch_kollywood.py
```

### 3. Run All Regions

```bash
# From project root
python scripts/orchestrate_pipeline.py
```

## ⚙️ Configuration Options

Edit `tmdb_api/config.py`:

```python
# Date range
START_YEAR = 1990
END_YEAR = 2024

# API rate limiting
REQUESTS_PER_SECOND = 4

# Data filtering
MIN_VOTE_COUNT = 10        # Minimum votes to include movie
MAX_PAGES_PER_YEAR = 50    # Max pages to fetch per year
```

## 📊 Output Files

Each region produces:

- `{region}_complete.csv` - Complete dataset (CSV)
- `{region}_complete.json` - Complete dataset (JSON)
- `{region}_YYYY.json` - Yearly data files
- `validation_report.json` - Data quality report

## ✅ Data Validation

The validator checks:

- ✅ Required fields present
- ✅ Data types correct
- ✅ Date formats valid
- ✅ Numeric ranges reasonable
- ✅ Regional compliance (language/country)
- ✅ No duplicates

## 📝 Logging

Logs are saved to:
- `logs/hollywood_collection_*.log`
- `logs/tollywood_collection_*.log`
- `logs/kollywood_collection_*.log`
- `logs/master_collection_*.log`

## 🔍 Monitoring Progress

Each collector shows:
- Progress bars for each year
- Movies collected per page
- Validation statistics
- Summary reports

## 🆘 Troubleshooting

**API Key Error:**
```
Please set your TMDB API key in config.py
```
→ Create `config.py` from template and add your API key

**Rate Limiting:**
```
Too many requests
```
→ Increase `min_request_interval` in `utils/api_helpers.py`

**Low Data Count:**
```
Few movies collected
```
→ Lower `MIN_VOTE_COUNT` in config.py

## 📈 Expected Results

**Hollywood:** ~5,000-10,000 movies (1990-2024)
**Tollywood:** ~1,000-3,000 movies (1990-2024)
**Kollywood:** ~1,000-3,000 movies (1990-2024)

*Actual counts depend on TMDB data availability and MIN_VOTE_COUNT setting*

---

**Built with 💰 by the BoxOffice CARTEL**
