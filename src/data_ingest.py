"""Ingest CSVs into SQLite/Postgres using SQLAlchemy."""
from pathlib import Path
import pandas as pd
from sqlalchemy import text
from .utils import get_engine

RAW_DIR = Path("data/raw")
DISTRICTS_CSV = RAW_DIR / "districts.csv"
CIVICS_CSV = RAW_DIR / "civics_results.csv"
DEMOS_CSV = RAW_DIR / "demographics.csv"

def _run_sql_file(conn, path: str):
    sql = Path(path).read_text()
    for stmt in sql.split(";"):        # run one statement at a time
        s = stmt.strip()
        if s:
            conn.execute(text(s))

def main():
    engine = get_engine()
    with engine.begin() as conn:
        _run_sql_file(conn, "sql/schema.sql")

    if DISTRICTS_CSV.exists() and CIVICS_CSV.exists() and DEMOS_CSV.exists():
        districts = pd.read_csv(DISTRICTS_CSV, dtype={"district_id": str})
        civics = pd.read_csv(CIVICS_CSV, dtype={"district_id": str})
        demos = pd.read_csv(DEMOS_CSV, dtype={"district_id": str})
        for df in (districts, civics, demos):
            df.columns = [c.strip().lower() for c in df.columns]
        with engine.begin() as conn:
            districts.to_sql("districts", conn, if_exists="append", index=False)
            civics.to_sql("civics_results", conn, if_exists="append", index=False)
            demos.to_sql("demographics", conn, if_exists="append", index=False)
    else:
        with engine.begin() as conn:
            _run_sql_file(conn, "sql/seeds.sql")

    print("Ingest complete.")

if __name__ == "__main__":
    main()
