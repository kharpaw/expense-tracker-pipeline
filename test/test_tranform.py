from datetime import date
from decimal import Decimal
from src.transform import clean_merchant, clean_amount, clean_date, clean_category

def test_remove_space():
    assert clean_merchant(" Neste ")=="Neste"
    
def test_empty():
    assert clean_merchant(float('nan'))=="Unknown" 
    
def clean_amount():
    assert clean_amount("-52.19") == Decimal("-52.19")
    
    
def test_date_iso():
    assert clean_date("2026-08-26") == date(2026, 8, 26)

def test_date_finnish():
    assert clean_date("28.04.2025") == date(2025, 4, 28)
    

def upper_category():
    assert clean_category('GROCERY') == 'grocery'