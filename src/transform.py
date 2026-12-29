import pandas as pd
from decimal import Decimal
from datetime import datetime

merchant_category={
    'Lidl':'groceries',
    'Neste':'transport',
    'Helen':'housing',
    'Fazer Café':'restaurants',
    'Työnantaja Oy':'salary',
    'Spotify': 'entertainment',
    'HSL': 'transport',
    'VR':'transport',
    'Vuokra Oy':'housing',
    'Tokmanni':'shopping',
    'K-Market':'groceries',
    'Prisma': 'groceries',
    'Kotipizza':'restaurants',
    'Clas Ohlson':'shopping',
    'Hesburger':'restaurants',
    'Finnkino':'entertainment',
    'Steam':'entertainment',
    'S-Market':'groceries',
    'Gigantti':'shopping',
    'Terveystalo':'health',
    'Yliopiston Apteekki':'health',
}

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


def transform(df):
    df = df.copy()
    df['merchant']= df['merchant'].apply(clean_merchant)
    df['amount']=df['amount'].apply(clean_amount)
    df['date']=df['date'].apply(clean_date)
    df['category']=df['category'].apply(clean_category) 
    df = df.drop_duplicates(subset='transaction_id')
    df['payment_method'] = df['payment_method'].fillna('Unknown')
    add = df['merchant'].map(merchant_category)
    df['category']=df['category'].fillna(add)
    df['category']=df['category'].fillna('Unknown')
    return df