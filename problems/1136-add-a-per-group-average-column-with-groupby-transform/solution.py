import pandas as pd

def solution(df):
    # work on a copy so the caller's DataFrame isn't modified
    df = df.copy()

    # transform("mean") computes each group's mean and puts it on every row
    # of that group, so the result has one value per original row,
    # in the original order
    df["group_avg"] = df.groupby("group")["value"].transform("mean")

    return df