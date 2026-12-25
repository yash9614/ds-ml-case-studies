# 12 — Instacart Data Transformation

**StrataScratch Data Project** | Instacart · Analytics Engineer / Data Engineer interview loop

Convert nested event payloads in `case.json` into three analytics-ready CSV tables, applying the exact quoting rules requested and converting timestamps to Brazilian time (America/Sao_Paulo, UTC-3).

## Pipeline

```mermaid
flowchart LR
    A[case.json<br/>raw events] --> B[load.py<br/>parse JSON + tz convert]
    B --> C[parse.py<br/>route by EventName]
    C --> D1[DynamicPriceRange]
    C --> D2[DynamicPriceOption]
    C --> D3[CuratedOfferOptions]
    D1 --> E[export.py<br/>selective quoting]
    D2 --> E
    D3 --> E
    E --> F1[DynamicPriceRange.csv<br/>25 rows]
    E --> F2[DynamicPriceOption.csv<br/>56 rows]
    E --> F3[CuratedOfferOptions.csv<br/>40 rows]
```

## Rules applied

| File | Quoted columns | Unquoted |
|------|----------------|----------|
| DynamicPriceRange.csv | Provider, OfferId | numbers, EnqueuedTimeSP |
| DynamicPriceOption.csv | Provider, OfferId, UniqueOptionId | BestPrice, EnqueuedTimeSP |
| CuratedOfferOptions.csv | CurationProvider, OfferId, DealerId, UniqueOptionId, OptionId, Eta, ProductBrand, DefeatPrimaryReason, DefeatReasons | booleans, scores, prices, EnqueuedTimeSP |

- Timestamps: `EnqueuedTimeUtc` → `America/Sao_Paulo` → `DD/MM/YYYY`
- Optional defeat fields default to empty string when missing
- Quoting is applied only at export time (no pre-baked quotes in the DataFrames)

## Layout

```
src/
  config.py      paths + timezone
  load.py        read JSON, convert to Brazilian time
  parse.py       three flatteners (range / option / curated)
  export.py      selective-quote CSV writer
data/raw/       place case.json here
output/         generated CSVs
tests/          placeholder pytest
```

## How to run

```powershell
uv sync
python -m src.export
```

Expected output:

```
DynamicPriceRange.csv     → 25 rows
DynamicPriceOption.csv    → 56 rows
CuratedOfferOptions.csv   → 40 rows
```

## Notes

- The source file `case.json` is not committed (see `.gitignore`).
- The three CSVs in `output/` are the deliverables.
- Timezone conversion uses `America/Sao_Paulo` (equivalent to the Brazil/East used in the reference solution).

## Tools

Python 3.10+, pandas, standard-library `csv` and `json`.
