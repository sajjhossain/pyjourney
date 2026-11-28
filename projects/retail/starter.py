from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent

def load_data():
    return pd.read_csv(ROOT / 'sales.csv')

def clean_data(df):
    raise NotImplementedError('Day 153: implement the documented cleaning policy')

def summarize(df):
    raise NotImplementedError('Days 154–157: compute metrics and grouped summaries')

if __name__ == '__main__':
    print(load_data().head())
