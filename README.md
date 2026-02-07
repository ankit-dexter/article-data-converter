# Article Data Converter

This project converts the AG News CSV dataset into
company-aligned data formats:

- One XML file per article (source of truth)
- Sharded JSONL for ML pipelines
- Sharded Parquet for scalable training

## Output formats
- XML: audit & ingestion
- JSONL: canonical ML dataset
- Parquet: performance-optimized dataset

## Run
```bash
pip install -r requirements.txt
python -m src.run_conversion
