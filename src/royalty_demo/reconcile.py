import pandas as pd

def reconcile(df: pd.DataFrame) -> dict:
    total_amount = float(df["amount"].sum())
    dup_count = int(df.duplicated(subset=["recording_key","territory","channel","report_period_start","report_period_end"]).sum())
    missing_ids = int(df["isrc"].isna().sum())
    return {
        "rows": int(len(df)),
        "total_amount": round(total_amount, 2),
        "duplicates": dup_count,
        "missing_isrc": missing_ids,
    }
