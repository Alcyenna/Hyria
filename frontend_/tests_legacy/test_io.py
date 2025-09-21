from pathlib import Path
from frontend_.lib.io import load_csv
import pytest
def test_load_csv_ok(tmp_path: Path):
    p = tmp_path / "x.csv"
    p.write_text("a,b\n1,2\n")
    df = load_csv(p)
    assert df.shape == (1, 2)
def test_load_csv_missing():
    with pytest.raises(FileNotFoundError):
        load_csv("nope.csv")
