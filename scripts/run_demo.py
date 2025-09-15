import argparse
from pathlib import Path
from royalty_demo.ingest import load_folder
from royalty_demo.entity_resolution import add_entity_resolution
from royalty_demo.reconcile import reconcile
from royalty_demo.report import write_summary

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=str, required=True)
    ap.add_argument("--out", type=str, required=True)
    args = ap.parse_args()

    in_dir = Path(args.input)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    df = load_folder(in_dir)
    if df.empty:
        print("No input files found")
        return
    df = add_entity_resolution(df)
    metrics = reconcile(df)

    df.to_parquet(out_dir / "normalized.parquet")
    df.to_csv(out_dir / "normalized.csv", index=False)

    write_summary(metrics, out_dir / "summary.html")
    print("Done. Metrics:", metrics)

if __name__ == "__main__":
    main()
