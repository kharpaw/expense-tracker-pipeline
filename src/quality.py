import pandas as pd
from datetime import date
 
def check_quality(df):
    future = df[df['date'] > date.today()]
    counting = len(future)
    duplicate = df[df['transaction_id'].duplicated()]
    count = len(duplicate)
    
    if counting > 0:
        raise ValueError(f"{counting} Count dates found")
    if count > 0:
        raise ValueError(f"{count} There are duplicate transaction ID")
    else:
        print('OK') 