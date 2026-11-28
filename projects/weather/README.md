# Weather ETL — Days 161–170
`weather.json` is original synthetic Open-Meteo-shaped data, not measured weather. Official API reference: https://open-meteo.com/en/docs. Use the fixture first; live extraction is optional and must use a timeout. Work locally from this folder.

| Day | Deliverable | Acceptance check |
|---|---|---|
|161|architecture.md: document input/output schema, UTC assumption and failure policy| time and temperature_2m arrays, stable key time |
|162|extract.py: read fixture; optionally fetch API with requests| preserve raw input and fail clearly on bad JSON |
|163|parse.py: pair timestamps and values; reject unequal array lengths| six raw records |
|164|transform.py: parse ISO timestamps, convert C to F| 0°C becomes 32°F |
|165|validate.py: reject null/non-numeric and outside -100..100°C| two invalid rows |
|166|load.py: write weather_clean.csv and weather_clean.json| identical records in both formats |
|167|config.py: use configurable input/output paths, log counts| no hard-coded personal paths |
|168|reliability.py: deduplicate by timestamp, rerun safely| 3 clean records, same on repeat |
|169|test_pipeline.py: test parsing, conversions and rejection| include mismatched arrays, null, out-of-range, duplicates |
|170|pipeline.py and README_PROJECT.md: orchestrate and document| `python pipeline.py`, then `python verify.py` |

Output contract: list of objects with `time`, `temperature_c`, `temperature_f` fields; CSV uses same headers. UTC is the supplied fixture timezone. Keep source files unchanged.
