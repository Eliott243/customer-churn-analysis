import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from fpdf import FPDF
from typing import Tuple, Dict

# Constants
COLORS = ['#2C3E50', '#E74C3C']

class ChurnReportGenerator:

    def __init__(self, data_path: str, output_dir: str = 'images'):
        """
        Initialize the generator.
        
        Args:
            data_path: Path to the CSV dataset.
            output_dir: Directory to save generated assets.
        """
        self.data_path = data_path
        self.output_dir = output_dir
        self.df = None
        self._prepare_environment()

    def _prepare_environment(self):
        """Ensure necessary directories exist."""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def load_data(self):
        """Loads and preprocesses the dataset."""
        if not os.path.exists(self.data_path):
            raise FileNotFoundError(f"Dataset not found at {self.data_path}")
        
        self.df = pd.read_csv(self.data_path)
        
        # Preprocessing / Feature Engineering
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
        plt.savefig(os.path.join(self.output_dir, filename), dpi=100)
        plt.close()

    def get_kpis(self) -> Dict[str, float]:
        """Calculates key performance indicators."""
        if self.df is None:
             raise ValueError("Data not loaded.")
             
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

        # Executive Summary
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '1. Executive Summary', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, (
            f"This analysis evaluates customer attrition for {kpis['total_customers']:,} accounts. "
            f"The current churn rate stands at {kpis['churn_rate']:.2f}%, representing a monthly revenue risk of "
            f"${kpis['monthly_revenue_risk']:,.2f}. Primary drivers include month-to-month contract terms and "
            "dissatisfaction among Fiber Optic users."
        ))
        pdf.ln(5)

        # KPIs
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '2. Key Performance Indicators', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.cell(0, 8, f"- Total Accounts Analyzed: {kpis['total_customers']:,}", 0, 1)
        pdf.cell(0, 8, f"- Overall Churn Rate: {kpis['churn_rate']:.2f}%", 0, 1)
        pdf.cell(0, 8, f"- Retention Rate: {kpis['retention_rate']:.2f}%", 0, 1)
        pdf.cell(0, 8, f"- Monthly Recurring Revenue (MRR) at Risk: ${kpis['monthly_revenue_risk']:,.2f}", 0, 1)
        pdf.ln(5)

        # Visualizations
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '3. Churn Driver Analysis', 0, 1, 'L')
        
        y_pos = pdf.get_y()
        chart1 = os.path.join(self.output_dir, 'churn_dist.png')
        chart2 = os.path.join(self.output_dir, 'churn_contract.png')
        chart3 = os.path.join(self.output_dir, 'churn_tenure.png')

        if os.path.exists(chart1):
            pdf.image(chart1, x=10, w=90)
        if os.path.exists(chart2):
            pdf.image(chart2, x=110, y=y_pos, w=90)
            
        pdf.ln(65)
        pdf.set_font("Arial", 'I', 9)
        pdf.multi_cell(0, 5, "Fig 1 & 2: Churn Distribution and Contract Impact.")
        pdf.ln(5)

        if os.path.exists(chart3):
            pdf.image(chart3, x=30, w=150)
        
        pdf.add_page()
        
        # Recommendations
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, '4. Strategic Recommendations', 0, 1, 'L')
        pdf.set_font("Arial", size=11)
        pdf.multi_cell(0, 7, """Based on the identified risk factors, we propose:

1.  **Contract Migration Campaign**: Target Month-to-Month users with incentives.
2.  **Fiber Optic Onboarding**: Improved support for new installations.
3.  **Early Lifecycle Engagement**: Automated retention flows for months 0-6.
""")

        pdf.output(output_path)
