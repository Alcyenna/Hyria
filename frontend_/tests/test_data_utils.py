import pandas as pd
from app.data_utils import load_jobs_csv, filter_jobs

def test_load_jobs_csv(tmp_path):
    p = tmp_path/"jobs.csv"
    p.write_text("id,title,exp,skills\n1,Data Scientist,3,python;ml\n2,Analyst,1,excel\n")
    df = load_jobs_csv(str(p))
    assert list(df.columns) == ["id","title","exp","skills"]
    assert df.shape == (2,4)
    assert df["exp"].dtype.kind in "iu"

def test_filter_jobs_by_query_and_skill():
    df = pd.DataFrame({
        "id":[1,2,3],
        "title":["Data Scientist","ML Engineer","HR Manager"],
        "exp":[3,5,2],
        "skills":["python;ml","ml;docker","people"],
    })
    out = filter_jobs(df, query="data", min_exp=2, skills=["python"])
    assert out.shape[0] == 1
    assert out.iloc[0]["title"] == "Data Scientist"

def test_filter_jobs_min_exp_only():
    df = pd.DataFrame({"title":["A","B"], "exp":[0,4], "skills":["x","y"]})
    out = filter_jobs(df, min_exp=3)
    assert out.shape[0] == 1
    assert out.iloc[0]["title"] == "B"
