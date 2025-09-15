import pandas as pd
from rapidfuzz import process, fuzz

def normalize_text(s: str | None) -> str:
    if not s:
        return ""
    return " ".join(s.strip().lower().split())

def add_entity_resolution(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["work_norm"] = df["work_title"].map(normalize_text)
    df["artist_norm"] = df["artist_name"].map(normalize_text)
    # demo: simple duplicate grouping by normalized keys or ISRC if present
    df["recording_key"] = df["isrc"].fillna("") + "|" + df["work_norm"] + "|" + df["artist_norm"]
    return df
