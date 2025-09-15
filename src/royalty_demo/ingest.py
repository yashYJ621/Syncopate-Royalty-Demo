import pandas as pd
import pdfplumber
from pathlib import Path
from .schema import CanonicalRow

def _read_xlsx(path: Path) -> pd.DataFrame:
    df = pd.read_excel(path)
    # Map columns if present; otherwise use defaults/synthetic mapping
    colmap = {
        "Title": "work_title",
        "Recording": "recording_title",
        "Artist": "artist_name",
        "ISRC": "isrc",
        "ISWC": "iswc",
        "Country": "territory",
        "Channel": "channel",
        "Units": "units",
        "Amount": "amount",
        "Currency": "currency",
        "PeriodStart": "report_period_start",
        "PeriodEnd": "report_period_end",
        "Source": "source",
        "StatementID": "statement_id",
    }
    for c in colmap:
        if c not in df.columns:
            # tolerate missing columns in demo
            df[c] = None
    df = df[list(colmap.keys())].rename(columns=colmap)
    return df

def _read_pdf(path: Path) -> pd.DataFrame:
    # naive PDF table extraction for demo; real pipelines should use robust mappers
    rows = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if not table:
                continue
            headers = table[0]
            for r in table[1:]:
                rec = dict(zip(headers, r))
                rows.append(rec)
    if not rows:
        return pd.DataFrame()
    df = pd.DataFrame(rows)
    # map like XLSX
    colmap = {
        "Title": "work_title",
        "Recording": "recording_title",
        "Artist": "artist_name",
        "ISRC": "isrc",
        "ISWC": "iswc",
        "Country": "territory",
        "Channel": "channel",
        "Units": "units",
        "Amount": "amount",
        "Currency": "currency",
        "PeriodStart": "report_period_start",
        "PeriodEnd": "report_period_end",
        "Source": "source",
        "StatementID": "statement_id",
    }
    for c in colmap:
        if c not in df.columns:
            df[c] = None
    df = df[list(colmap.keys())].rename(columns=colmap)
    return df

def load_folder(folder: Path) -> pd.DataFrame:
    parts = []
    for p in folder.glob("**/*"):
        if p.suffix.lower() in [".xlsx", ".xls"]:
            parts.append(_read_xlsx(p))
        elif p.suffix.lower() == ".pdf":
            parts.append(_read_pdf(p))
    if not parts:
        return pd.DataFrame()
    df = pd.concat(parts, ignore_index=True)
    # clean types
    if "amount" in df.columns:
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
    if "units" in df.columns:
        df["units"] = pd.to_numeric(df["units"], errors="coerce")
    # fill statement id
    df["statement_id"] = df["statement_id"].fillna(folder.name)
    return df
