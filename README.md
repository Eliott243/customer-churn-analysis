# Telco Customer Churn Analysis

End-to-end analysis pipeline identifying customer attrition drivers. Includes SQL data transformation, Python-based EDA, and automated reporting.

## Overview
Analysis of 7k+ customer records to determine retention opportunities. The pipeline processes raw CSV data, stores it in SQLite for segmentation analysis, and generates executive summaries via FPDF.

## Key Metrics
- **Churn Rate:** 26.5%
- **Risk Segments:** Month-to-Month contracts, Fiber Optic users.
- **Attrition Peak:** 0-6 months tenure.

## Features
- **Exploratory Data Analysis (EDA):** Python/Pandas implementation.
- **SQL Analysis:** Dedicated SQL module transforming raw CSV data into actionable insights using complex queries (CASE, Aggregations, Grouping).
- **Automated Reporting:** PDF Generation pipeline.

## Repository Structure
```
├── data/                   # Dataset (Telco Customer Churn)
├── src/                    # Source code (churn_analysis.py)
├── tests/                  # Unit tests
├── notebooks/              # Jupyter Notebooks
├── run_pipeline.py         # Main execution script
├── requirements.txt        # Dependencies
└── README.md               # Documentation
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

## Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/customer-churn-analysis.git
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Quick Start

1. **Install:**
```bash
pip install -r requirements.txt
```

2. **Run Pipeline:**
```bash
python run_pipeline.py
```
*Generates `Customer_Churn_Analysis_Report.pdf`*

3. **Tests:**
```bash
pytest
```

## Technologies Used
- **Pandas & NumPy:** Data manipulation and numerical operations.
- **SQLite3:** Database management and SQL querying.
- **Matplotlib & Seaborn:** Data visualization.
- **FPDF:** Programmatic PDF report generation.

## License
MIT License
