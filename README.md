# 📊 U.S. Unemployment Data Engineering Pipeline

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A complete end-to-end data engineering project processing **29,892 records** of U.S. unemployment data from the Bureau of Labor Statistics (1976-2022).

##  Project Overview
This pipeline demonstrates professional data engineering skills from raw data ingestion to interactive visualization. Key finding: Nevada reached 30.6% unemployment in 2020 - the highest recorded in the dataset.

##  Pipeline Architecture
CSV (29,892 records) → Data Ingestion → Cleaning → SQL Analysis → Enhanced Processing → Visualization → Insights

##  Project Structure
unemployment-data-analysis/
├── src/ # Python ETL & Analysis Scripts
│ ├── unemployment_pipeline.py # Main pipeline
│ ├── visualization.py # Chart generation
│ ├── analyze_data.py # Data analysis
│ ├── clean_data.py # Data cleaning
│ ├── inspect_data.py # Data inspection
│ ├── simple_pipeline.py # Simple pipeline
│ └── final_pipeline.py # Final pipeline
├── outputs/ # Generated Visualizations
│ ├── national_trend.png # 1976-2022 national trend
│ ├── state_comparison.png # State comparison chart
│ └── top_states_2020.png # COVID-19 impact analysis
├── data/ # Data Files
│ ├── sample_unemployment.csv # 100-record sample
│ └── [original data files] # Full dataset (excluded from Git)
├── database/ # SQLite Database (excluded from Git)
│ └── unemployment.db # 29,892 records, 12.4MB
├── requirements.txt # Python Dependencies
├── .gitignore # Excludes large files
└── README.md # This documentation


##  Key Insights & Findings
- **Peak Unemployment**: Nevada, 30.6% (2020 COVID-19 impact)
- **Data Volume**: 29,892 records processed with 0 duplicates
- **Time Range**: 1976-2022 (46 years of economic data)
- **Geographic Coverage**: All 50 U.S. states
- **Database Size**: 12.4MB SQLite database with 5 analysis tables

##  Technical Implementation

### **Data Processing Pipeline**
1. **Data Ingestion**: CSV → SQLite database transformation
2. **Data Cleaning**: Duplicate removal, standardization, validation
3. **SQL Analysis**: Complex queries for state/year comparisons
4. **Visualization**: Matplotlib/Seaborn charts for trend analysis

### **Technologies Used**
- **Python**: pandas, numpy, seaborn, matplotlib, sqlite3
- **Data Processing**: Custom ETL pipeline with data validation
- **Database**: SQLite3 with optimized queries
- **Visualization**: Professional statistical charts
- **Version Control**: Git/GitHub with proper .gitignore

## How to Run
```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the main pipeline
python src/unemployment_pipeline.py

# 3. Generate visualizations
python src/visualization.py

# 4. View results
#    - Charts: outputs/*.png
#    - Open in file explorer or image viewer

Skills Demonstrated
Data Engineering: End-to-end ETL pipeline design and implementation

SQL Analysis: Complex queries on large datasets (29,892 records)

Data Visualization: Professional chart creation and presentation

Project Management: Complete pipeline from conception to delivery

Documentation: Professional README and code organization

Version Control: GitHub repository management

Author
Kwabena Osei Tutu
Computer Engineering & Data Science Student
GitHub Portfolio

Data Source: U.S. Bureau of Labor Statistics
Project Completed: December 2025
Repository: https://github.com/Koseit8743-byte/unemployment-data-analysis

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.