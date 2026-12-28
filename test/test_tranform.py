from decimal import Decimal
from src.transform import clean_merchant

def test_remove_space():
    assert clean_merchant(" Neste ")=="Neste"
    
def test_empty():
    assert clean_merchant(float('nan'))=="Unknown" 
    
def clean_amount():
    assert clean_amount("-52.19") == Decimal("-52.19")