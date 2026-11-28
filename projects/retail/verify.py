from pathlib import Path
import pandas as pd
p=Path(__file__).parent
x=pd.read_csv(p/'cleaned.csv')
assert len(x)==7 and x.order_id.nunique()==6
assert abs(x.revenue.sum()-54)<1e-8
assert x.groupby('product').revenue.sum().to_dict()=={'Notebook':30,'Pen':24}
assert x.groupby(x.date.str[:7]).revenue.sum().to_dict()=={'2025-01':20,'2025-02':34}
print('Retail fixture acceptance checks passed.')
