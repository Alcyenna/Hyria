import pandas as pd
from typing import Iterable, Optional

def load_jobs_csv(path: str) -> pd.DataFrame:
    """Charge un CSV de postes (colonnes attendues: id,title,exp,skills)."""
    df = pd.read_csv(path)
    if "skills" in df.columns:
        df["skills"] = df["skills"].fillna("").astype(str)
    if "exp" in df.columns:
        df["exp"] = pd.to_numeric(df["exp"], errors="coerce").fillna(0).astype(int)
    return df

def filter_jobs(
    df: pd.DataFrame,
    query: Optional[str] = None,
    min_exp: Optional[int] = None,
    skills: Optional[Iterable[str]] = None,
) -> pd.DataFrame:
    """Filtre par texte, expérience min et skills (ET logique)."""
    out = df.copy()
    if query:
        q = query.lower()
        out = out[out["title"].str.lower().str.contains(q, na=False)]
    if min_exp is not None:
        out = out[out["exp"] >= int(min_exp)]
    if skills:
        for s in skills:
            s_lower = str(s).lower()
            out = out[out["skills"].str.lower().str.contains(s_lower, na=False)]
    return out.reset_index(drop=True)
