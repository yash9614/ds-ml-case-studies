import csv
from pathlib import Path
import pandas as pd
from src.config import OUTPUT_DIR
from src.load import load_case
from src.parse import (
    parse_dynamic_price_range,
    parse_dynamic_price_option,
    parse_curated_offer_options,
)

# Columns that must be written with surrounding quotes
QUOTE_COLS = {
    "DynamicPriceRange.csv": {"Provider", "OfferId"},
    "DynamicPriceOption.csv": {"Provider", "OfferId", "UniqueOptionId"},
    "CuratedOfferOptions.csv": {
        "CurationProvider", "OfferId", "DealerId", "UniqueOptionId",
        "OptionId", "Eta", "ProductBrand", "DefeatPrimaryReason", "DefeatReasons",
    },
}

def write_selective_quotes(df: pd.DataFrame, path: Path, quote_cols: set) -> None:
    """Write CSV quoting only the columns listed in quote_cols.

    Quotes are added by hand; the rest of the line is written raw so
    nothing is double-quoted or backslash-escaped.
    """
    with path.open("w", newline="", encoding="utf-8") as f:
        # Header
        f.write(",".join(df.columns) + "\n")

        for row in df.itertuples(index=False):
            parts = []
            for col, val in zip(df.columns, row):
                is_null = val is None or (isinstance(val, (float, int)) and pd.isna(val))
                if is_null:
                    parts.append("")
                elif col in quote_cols:
                    # Real quotes, no extra escaping
                    parts.append(f'"{val}"')
                else:
                    parts.append(str(val))
            f.write(",".join(parts) + "\n")

def export_csvs(output_dir: Path = OUTPUT_DIR) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    df = load_case()

    range_df = parse_dynamic_price_range(df)
    option_df = parse_dynamic_price_option(df)
    curated_df = parse_curated_offer_options(df)

    write_selective_quotes(
        range_df,
        output_dir / "DynamicPriceRange.csv",
        QUOTE_COLS["DynamicPriceRange.csv"],
    )
    write_selective_quotes(
        option_df,
        output_dir / "DynamicPriceOption.csv",
        QUOTE_COLS["DynamicPriceOption.csv"],
    )
    write_selective_quotes(
        curated_df,
        output_dir / "CuratedOfferOptions.csv",
        QUOTE_COLS["CuratedOfferOptions.csv"],
    )

    print(f"Wrote 3 CSVs to {output_dir}")
    print(f"  DynamicPriceRange.csv     → {len(range_df)} rows")
    print(f"  DynamicPriceOption.csv    → {len(option_df)} rows")
    print(f"  CuratedOfferOptions.csv   → {len(curated_df)} rows")


if __name__ == "__main__":
    export_csvs()
