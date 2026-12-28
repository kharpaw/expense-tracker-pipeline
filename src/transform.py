import pandas as pd
from decimal import Decimal

def clean_merchant(value):
    if pd.isna(value):
        return 'Unknown'
    return value.strip()

def clean_amount(value):
    if pd.isna(value):
        return None
    value = value.replace("€", "")
    value = value.replace(",",".")
    return Decimal(value.strip())