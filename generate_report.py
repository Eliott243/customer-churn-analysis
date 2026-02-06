#!/usr/bin/env python3
"""
Customer Churn Analysis Report Generator
========================================

 This script generates a PDF executive summary for the Customer Churn Analysis project.
 It loads the processed dataset, generates key visualizations, and compiles them into
 a professional PDF report using FPDF.

 Usage:
     python generate_report.py
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF
from typing import Tuple

# Constants
DATA_PATH = 'data/WA_Fn-UseC_-Telco-Customer-Churn.csv'
IMAGE_DIR = 'images'
REPORT_FILENAME = 'Customer_Churn_Analysis_Report.pdf'
COLORS = ['#2C3E50', '#E74C3C']  # Corporate Navy & Alert Red

class ChurnReportGenerator:
    """
    Handles data loading, visualization generation, and PDF report compilation.
    """

    def __init__(self, data_path: str):
        """
        Initialize the generator with the path to the dataset.
        """
        self.data_path = data_path
        self.df = None
        self._prepare_environment()

    def _prepare_environment(self):
        """Ensure necessary directories exist."""
        if not os.path.exists(IMAGE_DIR):
            os.makedirs(IMAGE_DIR)

    def load_data(self):
        """Loads and preprocesses the dataset."""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Dataset not found at {self.data_path}")
        
        self.df = pd.read_csv(self.data_path)
        
        # Data Cleaning & Feature Engineering
        self.df['TotalCharges'] = pd.to_numeric(self.df['TotalCharges'], errors='coerce')
        self.df.dropna(subset=['TotalCharges'], inplace=True)
        self.df['Churn_Binary'] = self.df['Churn'].apply(lambda x: 1 if x == 'Yes' else 0)

    def generate_visualizations(self):
        """Generates and saves all necessary charts for the report."""
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")

        # Chart 1: Overall Distribution
        self._save_plot('churn_dist.png', 
                        lambda: sns.countplot(x='Churn', data=self.df, palette=COLORS),
                        'Overall Churn Distribution', figsize=(6, 4))

        # Chart 2: Contract Type
        self._save_plot('churn_contract.png',
                        lambda: sns.countplot(x='Contract', hue='Churn', data=self.df, palette=COLORS),
                        'Churn by Contract Type', figsize=(8, 5))

        # Chart 3: Tenure KDE
        def plot_tenure():
            sns.kdeplot(self.df[self.df['Churn']=='Yes']['tenure'], color=COLORS[1], fill=True, label='Churned')
            sns.kdeplot(self.df[self.df['Churn']=='No']['tenure'], color=COLORS[0], fill=True, label='Retained')
            plt.legend()
        
        self._save_plot('churn_tenure.png', plot_tenure, 
                        'Tenure Distribution by Churn Status', figsize=(8, 5))

    def _save_plot(self, filename: str, plot_func, title: str, figsize: Tuple[int, int]):
        """Helper to create, save, and close plots."""
        plt.figure(figsize=figsize)
        plot_func()
        plt.title(title)
        plt.tight_layout()
        plt.savefig(os.path.join(IMAGE_DIR, filename), dpi=100)
        plt.close()

    def get_kpis(self) -> dict:
        """Calculates key performance indicators."""
        total = len(self.df)
        churn_count = self.df['Churn_Binary'].sum()
        churn_rate = (churn_count / total) * 100
        monthly_loss = self.df[self.df['Churn'] == 'Yes']['MonthlyCharges'].sum()
        
        return {
            'total_customers': total,
            'churn_rate': churn_rate,
            'retention_rate': 100 - churn_rate,
            'monthly_revenue_risk': monthly_loss
        }

    def generate_pdf(self, output_path: str):
        """Compiles the final PDF report."""
        kpis = self.get_kpis()
        
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        # Header
        pdf.set_font("Arial", 'B', 16)
        pdf.cell(0, 10, 'Customer Churn Analysis & Strategic Recommendations', 0, 1, 'C')
        pdf.ln(10)

        # 1. Executive Summary
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '1. Executive Summary', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, (
            f"This analysis evaluates customer attrition for {kpis['total_customers']:,} accounts. "
            f"The current churn rate stands at {kpis['churn_rate']:.2f}%, representing a monthly revenue risk of "
            f"${kpis['monthly_revenue_risk']:,.2f}. Primary drivers include month-to-month contract terms and "
            "dissatisfaction among Fiber Optic users. We recommend targeted retention campaigns and onboarding improvements."
        ))
        pdf.ln(5)

        # 2. Key Metrics
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '2. Key Performance Indicators', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.cell(0, 8, f"- Total Accounts Analyzed: {kpis['total_customers']:,}", 0, 1)
        pdf.cell(0, 8, f"- Overall Churn Rate: {kpis['churn_rate']:.2f}%", 0, 1)
        pdf.cell(0, 8, f"- Retention Rate: {kpis['retention_rate']:.2f}%", 0, 1)
        pdf.cell(0, 8, f"- Monthly Recurring Revenue (MRR) at Risk: ${kpis['monthly_revenue_risk']:,.2f}", 0, 1)
        pdf.ln(5)

        # 3. Visualizations
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '3. Churn Driver Analysis', 0, 1, 'L')
        
        # Layout: Comparison of Dist vs Contract
        y_pos = pdf.get_y()
        pdf.image(os.path.join(IMAGE_DIR, 'churn_dist.png'), x=10, w=90)
        pdf.image(os.path.join(IMAGE_DIR, 'churn_contract.png'), x=110, y=y_pos, w=90)
        pdf.ln(65)
        
        pdf.set_font("Arial", 'I', 9)
        pdf.multi_cell(0, 5, "Fig 1 (Left): Overall churn distribution. Fig 2 (Right): Churn rate is significantly higher for Month-to-Month contracts compared to 1 or 2-year commitments.")
        pdf.ln(5)

        # Tenure
        pdf.image(os.path.join(IMAGE_DIR, 'churn_tenure.png'), x=30, w=150)
        pdf.ln(5)
        pdf.multi_cell(0, 5, "Fig 3: Attrition risk is highest in the first 0-6 months (red peak). Long-term retention stabilizes significantly after the first year.")
        
        pdf.add_page()
        
        # 4. Recommendations
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '4. Strategic Recommendations', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, """Based on the identified risk factors, we propose the following high-impact actions:

1.  **Contract Migration Campaign**:
    Target month-to-month users with a 'Loyalty Discount' (10-15%) for upgrading to annual contracts. This directly addresses the highest risk segment.

2.  **Fiber Optic Onboarding Program**:
    Implement a 'White Glove' support check-in (Day 3, Day 14) for new Fiber Optic installations to resolve setup issues early and prevent early dissatisfaction.

3.  **Early Lifecycle Engagement**:
    Deploy an automated email series during the first 6 months to educate users on service features and value, increasing 'stickiness' during the high-risk window.

4.  **Payment Method Incentives**:
    Incentivize 'Auto-Pay' (Credit Card/Bank Transfer) over Electronic Check to reduce involuntary churn from missed payments and increase commitment.
""")

        # 5. Impact
        pdf.ln(5)
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '5. Business Impact Projection', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, (
            "Conservative estimates suggest these initiatives could reduce churn by 10% year-over-year. "
            f"This would recover approximately ${kpis['monthly_revenue_risk'] * 0.10:,.2f} in monthly revenue, "
            f"translating to an annual retained value of ${(kpis['monthly_revenue_risk'] * 0.10 * 12):,.2f}."
        ))

        pdf.output(output_path)
        print(f"Report generated successfully: {output_path}")

if __name__ == "__main__":
    print("Initializing Report Generation...")
    generator = ChurnReportGenerator(DATA_PATH)
    generator.load_data()
    generator.generate_visualizations()
    generator.generate_pdf(REPORT_FILENAME)
    print("Done.")
