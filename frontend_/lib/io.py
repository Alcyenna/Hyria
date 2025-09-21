from pathlib import Path
import pandas as pd
def load_csv(path: str | Path) -> pd.DataFrame:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {p}")
    return pd.read_csv(p)
def load_csv_url(url: str, nrows: int | None = None) -> pd.DataFrame:
    return pd.read_csv(url, nrows=nrows)
