# Customer Churn Analysis

## Project Overview
This project provides a comprehensive analysis of customer churn for a telecommunications provider. The goal is to identify key churn drivers and formulate data-driven retention strategies. We analyze demographic data, account information, and service usage patterns to uncover actionable business insights.

## Key Findings
- **Overall Churn Rate:** ~26.5%
- **High Risk Segments:** Users on **Month-to-Month contracts** and those subscribing to **Fiber Optic** internet services.
- **Critical Period:** The first 6 months of tenure usually see the highest attrition rates.

## Repository Structure
```
├── data/                   # Dataset (Telco Customer Churn)
├── notebooks/              # Jupyter Notebooks for EDA and detailed analysis
├── src/                    # Source code for analysis modules (if applicable)
├── images/                 # Generated visualizations for reports
├── generate_report.py      # Script to generate the PDF executive summary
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

### Usage
**Run the Analysis:**
Launch the Jupyter Notebook to view the interactive exploratory analysis:
```bash
jupyter notebook notebooks/01_EDA.ipynb
```

**Generate PDF Report:**
Run the generation script to create a standalone PDF executive summary:
```bash
python generate_report.py
```
The report will be saved as `Customer_Churn_Analysis_Report.pdf`.

## Technologies Used
- **Pandas & NumPy:** Data manipulation and numerical operations.
- **Matplotlib & Seaborn:** Data visualization.
- **FPDF:** Programmatic PDF report generation.

## License
MIT License
