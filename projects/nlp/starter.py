from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
ROOT=Path(__file__).resolve().parent

def load_data():
    return pd.read_csv(ROOT/'messages.csv')

def clean(text):
    raise NotImplementedError('Day 173: normalize whitespace and case')

def split(df):
    raise NotImplementedError('Day 174: stratified deterministic split')

if __name__=='__main__':
    print(load_data().label.value_counts())
