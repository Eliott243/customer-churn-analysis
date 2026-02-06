import pytest
import os
import pandas as pd
from src.churn_analysis import ChurnReportGenerator

# Mock data path
TEST_DATA_PATH = 'data/WA_Fn-UseC_-Telco-Customer-Churn.csv'

@pytest.fixture
def generator():
    """Fixture to initialize generator."""
    if not os.path.exists(TEST_DATA_PATH):
        pytest.skip("Data file not found, skipping integration tests")
    return ChurnReportGenerator(TEST_DATA_PATH, output_dir='test_images')

def test_data_loading(generator):
    """Test if data loads correctly and shape is reasonable."""
    generator.load_data()
    assert generator.df is not None
    assert not generator.df.empty
    assert 'Churn_Binary' in generator.df.columns

def test_kpi_calculation(generator):
    """Test if KPIs are calculated within expected ranges."""
    generator.load_data()
    kpis = generator.get_kpis()
    
    assert 'churn_rate' in kpis
    assert 0 <= kpis['churn_rate'] <= 100
    assert kpis['total_customers'] > 0

def test_visualization_generation(generator):
    """Test if image files are created."""
    generator.load_data()
    generator.generate_visualizations()
    
    assert os.path.exists('test_images/churn_dist.png')
    assert os.path.exists('test_images/churn_contract.png')
    
    # Cleanup
    for f in os.listdir('test_images'):
        os.remove(os.path.join('test_images', f))
    os.rmdir('test_images')
