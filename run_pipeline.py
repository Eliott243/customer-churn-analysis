#!/usr/bin/env python3
import sys
import os
from src.churn_analysis import ChurnReportGenerator

def main():
    print("Starting pipeline...")
    
    data_path = 'data/WA_Fn-UseC_-Telco-Customer-Churn.csv'
    
    if not os.path.exists(data_path):
        print(f"Error: Data not found at {data_path}")
        sys.exit(1)
        
    try:
        generator = ChurnReportGenerator(data_path)
        generator.load_data()
        generator.generate_visualizations()
        
        output_file = 'Customer_Churn_Analysis_Report.pdf'
        generator.generate_pdf(output_file)
        
        print(f"Artifact generated: {output_file}")
        
    except Exception as e:
        print(f"\n[CRITICAL ERROR] Pipeline failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
