import json
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,f1_score
p=Path(__file__).parent
raw=pd.read_csv(p/'messages.csv'); pred=pd.read_csv(p/'predictions.csv'); report=json.loads((p/'report.json').read_text())
_,test=train_test_split(raw.index,test_size=.25,random_state=42,stratify=raw.label)
assert len(pred)==6 and set(pred.row_id)==set(test)
assert all(raw.loc[r.row_id,'label']==r.true and r.predicted in {'ham','spam'} for r in pred.itertuples())
assert abs(report['accuracy']-accuracy_score(pred.true,pred.predicted))<1e-8
assert abs(report['macro_f1']-f1_score(pred.true,pred.predicted,average='macro'))<1e-8
print('NLP fixture acceptance checks passed (does not prove leakage-free training).')
