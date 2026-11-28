# Text classification — Days 171–180
`messages.csv` is a tiny, original synthetic teaching fixture. It is not a benchmark and cannot establish real-world accuracy. Optional real data: https://archive.ics.uci.edu/dataset/228/sms+spam+collection. Work locally with pandas and scikit-learn. Do not publish personal messages.

| Day | Deliverable | Acceptance check |
|---|---|---|
|171|load_dataset.py: read messages.csv, validate labels| 24 rows, 12 per class |
|172|explore_data.py: compute class counts and message lengths| report counts and limitations |
|173|preprocessing.py: normalize whitespace; document choice about lowercase| clean('  WIN   NOW ') == 'win now' |
|174|split_data.py: stratify with test_size=.25, random_state=42| 18 train, 6 test, 3 test per class, disjoint indexes |
|175|features.py: create TF-IDF pipeline| fit vocabulary on training only |
|176|train.py: fit LogisticRegression and MultinomialNB pipelines| train both on same split, never fit on test |
|177|evaluate.py: generate metrics and confusion matrix| predictions.csv with row_id,true,predicted for all 6 held-out rows |
|178|error_analysis.py: inspect incorrect predictions| report examples and possible reasons; do not tune on test |
|179|predict.py: save fitted pipeline and test new messages| load only your own trusted serialized model |
|180|README_PROJECT.md: explain data, split, methods, results, limitations| run `python verify.py`; report actual results, not targets |

Store predictions for one selected model in predictions.csv. `row_id` is the zero-based row number from messages.csv. Save report.json with `accuracy` and `macro_f1` as numerical values. Selection based on this tiny test set is exploratory only; real work needs a validation set and independent final test set.
