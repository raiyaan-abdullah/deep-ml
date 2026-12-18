import pandas as pd

def solution(df1, df2, df3):
    combined = df1.merge(df2, on="emp_id", how = "inner")
    result = combined.merge(df3, on="emp_id", how = "left")

    return result[["emp_id", "name", "dept", "salary"]].reset_index(drop=True)