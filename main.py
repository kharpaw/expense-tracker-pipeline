from src.extract import extract_file
from src.transform import transform
from src.load_data import add_transactions
from src.quality import check_quality

df = extract_file("Data/raw/raw.csv")
clean = transform(df)
check_quality(clean)
print(clean.shape)
print(clean.head())
print(clean.isna().sum())
print(clean['category'].value_counts())
add_transactions(clean)
check_quality(clean)