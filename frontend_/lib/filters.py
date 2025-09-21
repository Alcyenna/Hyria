import pandas as pd
def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
    return df
def filter_min_score(df: pd.DataFrame, col: str = "score", min_score: float = 0.0) -> pd.DataFrame:
    if col not in df.columns:
        return df
    return df[df[col] >= min_score]
