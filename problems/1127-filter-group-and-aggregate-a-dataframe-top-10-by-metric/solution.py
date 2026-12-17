import pandas as pd

def solution(df):
    completed = df[df["status"] == "completed"]
    # as_index=False keeps "region" as a regular column instead of making it the index,
    # so the result is a DataFrame with "region" and "amount" columns
    totals = completed.groupby("region", as_index=False)["amount"].sum()
    # kind="mergesort" is a stable sort: regions with equal totals keep their
    # existing (alphabetical, from groupby) order instead of being shuffled
    result = totals.sort_values("amount",ascending=False,kind="mergesort")
    # reset_index(drop=True) renumbers the rows 0, 1, 2, ... after sorting,
    # and drop=True discards the old index instead of adding it as a column
    result = result.head(10).reset_index(drop=True)
    return result[["region","amount"]]