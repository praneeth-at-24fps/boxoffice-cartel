# 🎬 BoxOffice CARTEL - Complete Indian Cinema Dataset

## 📁 Folder Organization

```
boxoffice-cartel/
│
├── 01_raw_data/                           # Source data files
│   └── indian_cinema_complete.csv         # ALL Indian movies (45,372)
│
├── 02_snowflake/                          # Snowflake database scripts
│   ├── setup_scripts/                     # Database creation
│   ├── bronze_layer/                      # Raw data loading
│   ├── silver_layer/                      # Data cleaning
│   └── gold_layer/                        # Business logic
│
├── 03_dbt/                                # dbt transformation project
│   └── (to be created)
│
├── 04_powerbi/                            # Power BI dashboards
│   └── (to be created)
│
├── 05_documentation/                      # Project documentation
│   └── (guides and schemas)
│
└── 06_scripts/                            # Python utilities
    └── (processing scripts)
```

## 📊 Complete Dataset Summary

### Indian Cinema - ALL Languages
- **Total Movies:** 45,372
- **Year Range:** 1913-2024 (112 years)
- **Languages:** 19 different languages
- **File:** `01_raw_data/indian_cinema_complete.csv`

### Top 10 Languages by Movie Count
1. **Hindi**: 13,529 movies (29.8%)
2. **Tamil**: 5,527 movies (12.2%)
3. **Malayalam**: 5,506 movies (12.1%)
4. **Telugu**: 4,987 movies (11.0%)
5. **Bengali**: 3,992 movies (8.8%)
6. **Kannada**: 3,003 movies (6.6%)
7. **Marathi**: 2,151 movies (4.7%)
8. **Urdu**: 2,061 movies (4.5%)
9. **Punjabi**: 1,699 movies (3.7%)
10. **Nepali**: 745 movies (1.6%)

### Dataset Columns
- **ID**: IMDb movie identifier
- **Movie Name**: Title of the movie
- **Year**: Release year
- **Timing(min)**: Duration in minutes
- **Rating(10)**: IMDb rating (0-10)
- **Votes**: Number of votes
- **Genre**: Movie genre(s)
- **Language**: Original language

## 🎯 Project Scope

This project analyzes **ALL Indian cinema** across:
- Bollywood (Hindi)
- Tollywood (Telugu)
- Kollywood (Tamil)
- Mollywood (Malayalam)
- Sandalwood (Kannada)
- And 14 more regional industries

## 🚀 Next Steps

1. **Phase 2:** Set up Snowflake database
2. **Phase 3:** Create dbt transformation models
3. **Phase 4:** Build Power BI dashboard

## 📝 Notes

- Complete dataset includes ALL 19 Indian languages
- Ready for Snowflake Bronze layer import
- Source: 50,000+ Indian Movies Dataset (Kaggle)
- Data spans 112 years of Indian cinema history
