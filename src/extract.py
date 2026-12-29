import pandas as pd


def extract_file(path):
    return pd.read_csv(path, dtype=str)
