import pandas as pd

def solution(df):
    completed = df[df["status"] == "completed"]
    totals = completed.groupby("region", as_index=False)["amount"].sum()
    result = totals.sort_values("amount", ascending=False,kind="mergesort")
    result = result.head(10).reset_index(drop=True)
    return result[["region","amount"]]