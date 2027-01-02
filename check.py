import pandas as pd
from datetime import date
from src.extract import extract_file
from src.transform import transform

clean = transform(extract_file('Data/raw/raw.csv'))
cleans = clean[clean['date'] > date(2026, 12, 28)]
# print('Dates: ', len(cleans))

category = clean[(clean['amount']> 0) & (clean['category']!= 'salary')]
# print(category)

unknown = clean[(clean['merchant'] == 'Unknown') & (clean['amount'] < -500) ]
print(unknown['category'].value_counts())
