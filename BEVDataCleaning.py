

import sqlite3
import sys
from pathlib import Path
import pandas as pd


DEFAULT_CSV = "EVCounts2026.csv"
INPUT_FILE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(DEFAULT_CSV)
CLEAN_CSV_OUT = f"cleaned_{INPUT_FILE.name}"
DB_OUT = "cleaned_data.db"


def clean_dataset(file_path: Path) -> None:

    if not file_path.exists():
        print(f"[ERROR] Could not find '{file_path}' in this folder.")
        print("Move EVCounts2026.csv into the exact same folder as clean_data.py and try again.")
        return


    print(f"[1/8] Reading raw file: {file_path.name}...")
    df = pd.read_csv(file_path, low_memory=False)
    raw_row_count = len(df)
    raw_col_count = len(df.columns)


    print("[2/8] Standardizing column headers to snake_case...")
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(r"[^\w]+", "_", regex=True)
        .str.strip("_")
    )

    print("[3/8] Dropping completely empty rows and columns...")
    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")


    print("[4/8] Checking for and removing duplicate rows...")
    before_dedup = len(df)
    df = df.drop_duplicates()
    duplicates_removed = before_dedup - len(df)


    print("[5/8] Trimming whitespace and fixing empty text cells...")
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({"nan": pd.NA, "None": pd.NA, "NULL": pd.NA, "": pd.NA})


    print("[6/8] Converting formatted numbers and currency strings to numeric...")
    for col in df.select_dtypes(include="object").columns:
        non_null = df[col].dropna()
        if not non_null.empty and non_null.str.match(r"^\$?-?[\d,]+\.?\d*$").all():
            df[col] = (
                df[col]
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
            )
            df[col] = pd.to_numeric(df[col], errors="coerce")


    print("[7/8] Standardizing date columns (YYYY-MM-DD)...")
    for col in df.columns:
        if "date" in col:
            parsed_dates = pd.to_datetime(df[col], errors="coerce", format="mixed")
            if parsed_dates.notna().sum() > (len(df) * 0.5):
                df[col] = parsed_dates.dt.strftime("%Y-%m-%d")


    print("[8/8] Saving cleaned CSV and loading into SQLite database...")
    df.to_csv(CLEAN_CSV_OUT, index=False)

    table_name = file_path.stem.lower().replace("-", "_").replace(" ", "_")
    with sqlite3.connect(DB_OUT) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)


    missing_cells = int(df.isna().sum().sum())
    print("\n==============================================")
    print("           DATA CLEANING COMPLETE             ")
    print("==============================================")
    print(f"Source File:        {file_path.name}")
    print(f"Raw Rows:           {raw_row_count:,}")
    print(f"Duplicates Removed: {duplicates_removed:,}")
    print(f"Final Clean Rows:   {len(df):,}")
    print(f"Columns Kept:       {len(df.columns)} (of {raw_col_count})")
    print(f"Clean Columns:      {', '.join(df.columns)}")
    print(f"Remaining Nulls:    {missing_cells:,} empty cells across table")
    print("----------------------------------------------")
    print(f"Clean CSV Saved:    {CLEAN_CSV_OUT}")
    print(f"SQLite DB Saved:    {DB_OUT} (Table: '{table_name}')")
    print("==============================================\n")


if __name__ == "__main__":
    clean_dataset(INPUT_FILE)

#-----------------------------------------


