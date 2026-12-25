import pandas as pd
from src.config import RAW_JSON, TARGET_TZ

def load_case(path=RAW_JSON) -> pd.DataFrame:
    df = pd.read_json(path)
    df["EnqueuedTimeUtc"] = (
        pd.to_datetime(df["EnqueuedTimeUtc"], utc=True)
        .dt.tz_convert(TARGET_TZ)
    )
    return df
