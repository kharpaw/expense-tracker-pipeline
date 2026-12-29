from src.extract import extract_file
from src.transform import transform
from src.load_data import add_transactions

df = extract_file("Data/raw/raw.csv")
clean = transform(df)
print(clean.shape)
print(clean.head())
print(clean.isna().sum())
print(clean['category'].value_counts())
add_transactions(clean)