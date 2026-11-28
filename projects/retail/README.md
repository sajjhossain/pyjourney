# Retail sales analysis — Days 151–160
The bundled sales.csv is original synthetic data for offline reproducibility. It is not UCI data. Optional real dataset: https://archive.ics.uci.edu/dataset/352/online+retail. Use local Python with pandas and matplotlib; run from this folder. Do not publish private information.

| Day | Implement and save | Acceptance check |
|---|---|---|
|151|`overview.py`: load CSV, inspect shape/types, write five questions in `questions.md`| 11 raw rows; explain order versus line item |
|152|`quality.py`: report nulls, duplicates, nonpositive quantity/price| 1 exact duplicate, 1 missing quantity, 1 missing customer, 1 negative quantity, 1 negative price |
|153|`clean.py`: remove exact duplicates and rows with missing quantity or nonpositive quantity/price; retain unknown customer| 7 clean rows; do not drop anonymous sales |
|154|`metrics.py`: add quantity*unit_price, save cleaned.csv| total revenue 54; 6 distinct orders |
|155|`trends.py`: group revenue by month, save monthly.csv| January 20, February 34 |
|156|`products.py`: aggregate by product, save products.csv| Notebook 30, Pen 24 |
|157|`customers.py`: aggregate by known customer, report unknown separately| C1 21, C2 9, C3 3, C4 15, unknown 6 |
|158|`charts.py`: save labeled monthly and product charts| two nonempty PNG files |
|159|`main.py`: orchestrate clean/metrics/report and save outputs| `python main.py` reproduces outputs from raw input |
|160|`README_PROJECT.md`: explain data policy, metrics, limitations and how to run| document treatment of returns, duplicates, and missing customer; verify outputs with `python verify.py` |

Use the starter.py skeleton only as a starting point. The final workflow must reproduce the results, not simply print the expected numbers. Recalculate on other fixtures to check generalization.
