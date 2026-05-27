# 💰 BoxOffice CARTEL 🎬

**Controlling the Data. Dominating the Insights.**

---

## 🎯 Project Overview

**BoxOffice CARTEL** is a comprehensive cinema analytics platform that tracks and analyzes box office performance across three major film industries from 1990 to 2024:

- 🇺🇸 **Hollywood** (English Cinema)
- 🇮🇳 **Tollywood** (Telugu Cinema)
- 🇮🇳 **Kollywood** (Tamil Cinema)

This project demonstrates a complete modern data stack implementation, combining API integration, cloud data warehousing, data transformation, and business intelligence visualization.

---

## 🏗️ Architecture

```
┌──────────────────────────────────────┐
│         TMDB API                     │
│  (Hollywood/Tollywood/Kollywood)     │
│         1990-2024                    │
└──────────────┬───────────────────────┘
               ↓
┌──────────────────────────────────────┐
│    Python Data Collection Scripts    │
│  - Regional filtering & enrichment   │
│  - Data validation & quality checks  │
└──────────────┬───────────────────────┘
               ↓
┌──────────────────────────────────────┐
│      Snowflake Data Warehouse        │
│  🥉 BRONZE: Raw API responses        │
│  🥈 SILVER: Cleaned & standardized   │
│  🥇 GOLD: Business metrics           │
└──────────────┬───────────────────────┘
               ↓
┌──────────────────────────────────────┐
│       dbt Transformations            │
│  - Regional aggregations             │
│  - Trend calculations                │
│  - Cross-regional analytics          │
└──────────────┬───────────────────────┘
               ↓
┌──────────────────────────────────────┐
│    Power BI Dashboard (5 Pages)      │
│  Interactive cross-regional insights │
└──────────────────────────────────────┘
```

---

## 📊 Dashboard Pages

### **Page 1: Global Market Overview**
*"How are Hollywood, Tollywood & Kollywood performing?"*
- Market share analysis
- Regional revenue trends (1990-2024)
- Growth rate comparisons

### **Page 2: Box Office & ROI Analysis**
*"What drives financial success across regions?"*
- Budget vs Revenue analysis
- ROI by genre and region
- Profitability matrices

### **Page 3: Ratings & Audience Preferences**
*"What do audiences love in each region?"*
- Rating trends over time
- Genre preferences by region
- Critics vs Audience analysis

### **Page 4: Content & Industry Trends**
*"How has cinema evolved from 1990 to 2024?"*
- Genre evolution timeline
- Top directors and actors by region
- Technology impact (VFX, runtime trends)

### **Page 5: Strategic Insights & Predictions**
*"Where should studios invest in 2025?"*
- Investment recommendations
- Optimal release windows
- Risk-adjusted returns by genre/region

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Data Source** | TMDB API | Movie metadata, ratings, revenue |
| **Data Collection** | Python 3.x | API integration, data extraction |
| **Data Warehouse** | Snowflake | Cloud data storage & processing |
| **Transformation** | dbt (Data Build Tool) | Data modeling & business logic |
| **Visualization** | Power BI | Interactive dashboards |
| **Version Control** | Git/GitHub | Code management |

---

## 📁 Project Structure

```
boxoffice-cartel/
├── data_collection/        # API scripts
│   ├── tmdb_api/          # TMDB API integration
│   └── utils/             # Helper functions
├── raw_data/              # Raw API responses
│   ├── hollywood/
│   ├── tollywood/
│   └── kollywood/
├── snowflake/             # Snowflake SQL scripts
├── dbt_cartel/            # dbt project
│   └── models/
│       ├── bronze/        # Raw data models
│       ├── silver/        # Cleaned data
│       └── gold/          # Business metrics
├── powerbi/               # Power BI files
├── docs/                  # Documentation
└── scripts/               # Utility scripts
```

---

## 🚀 Getting Started

### **Prerequisites**
- Python 3.8+
- Snowflake account
- TMDB API key (free)
- Power BI Desktop
- dbt Core

### **Setup Steps**

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/boxoffice-cartel.git
   cd boxoffice-cartel
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure TMDB API**
   - Get your free API key from [TMDB](https://www.themoviedb.org/settings/api)
   - Add to `data_collection/tmdb_api/config.py`

4. **Set up Snowflake**
   - Run scripts in `snowflake/` folder
   - Configure dbt profile

5. **Run data collection**
   ```bash
   python data_collection/tmdb_api/fetch_hollywood.py
   python data_collection/tmdb_api/fetch_tollywood.py
   python data_collection/tmdb_api/fetch_kollywood.py
   ```

6. **Run dbt transformations**
   ```bash
   cd dbt_cartel
   dbt run
   ```

7. **Open Power BI dashboard**
   - Connect to Snowflake GOLD layer
   - Refresh data

---

## 📈 Key Insights

*(To be updated after analysis)*

- 🎬 **35 years of cinema evolution** tracked
- 💰 **Cross-regional performance** comparison
- 📊 **Genre trends** and shifts over decades
- 🎯 **Investment recommendations** based on data

---

## 🤝 Contributing

This is a portfolio project, but suggestions and feedback are welcome!

---

## 📄 License

MIT License - Feel free to use this project for learning purposes.

---

## 👤 Author

**Your Name**
- Portfolio: [your-portfolio.com]
- LinkedIn: [your-linkedin]
- GitHub: [@yourusername]

---

## 🙏 Acknowledgments

- **TMDB** for providing comprehensive movie data API
- **Snowflake** for cloud data warehousing
- **dbt Labs** for the amazing transformation tool
- **Microsoft** for Power BI

---

**Built with 💰 by the BoxOffice CARTEL**

*Controlling the Data. Dominating the Insights.*

