import pandas as pd
from frontend_.lib.filters import normalize_columns, filter_min_score
def test_normalize_columns():
    df = pd.DataFrame(columns=[" Full Name ", "Role"])
    out = normalize_columns(df)
    assert "full_name" in out.columns and "role" in out.columns
def test_filter_min_score():
    df = pd.DataFrame({"score":[0.2, 0.8, 0.5]})
    out = filter_min_score(df, min_score=0.6)
    assert list(out["score"]) == [0.8]
