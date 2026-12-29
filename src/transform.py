import pandas as pd
from decimal import Decimal
from datetime import datetime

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


def clean_date(value):
    if '.' in value:
        return datetime.strptime(value,"%d.%m.%Y").date()
    return datetime.strptime(value, "%Y-%m-%d").date()


def clean_category(value):
    if pd.isna(value):
        return None
    return value.strip().lower()
