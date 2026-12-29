import pandas as pd
from src.db import connecting


def add_transactions(df):
    conn = connecting()
    cur = conn.cursor()
    
    for row in df.itertuples():
        amount = row.amount
        if pd.isna(amount):
            amount = None
    
        cur.execute(
    """
    insert into tracking(transaction_id, booked_at, merchant, category, amount, payment_method)
    values(%s,%s,%s,%s,%s,%s)
    on conflict(transaction_id) do nothing
    """,
    (row.transaction_id, row.date, row.merchant, row.category, amount, row.payment_method)
)
    conn.commit()
    cur.close()
    conn.close()
    
    