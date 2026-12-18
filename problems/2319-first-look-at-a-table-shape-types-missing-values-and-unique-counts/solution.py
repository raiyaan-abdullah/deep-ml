import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape
    summary = pd.DataFrame({
        "column" : list(df.columns),
        "dtype" : [str(t) for t in df.dtypes],
        "missing" : df.isna().sum().tolist(),
        "unique" : df.nunique().tolist()
    })

    return shape, summary
