import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def extract(path=ROOT/'weather.json'):
    return json.loads(path.read_text())

def parse(payload):
    raise NotImplementedError('Day 163: validate lengths and pair arrays')

def transform(records):
    raise NotImplementedError('Days 164–165: convert and validate')

def load(records):
    raise NotImplementedError('Day 166: write CSV and JSON')

if __name__=='__main__':
    print(extract())
