import pandas as pd

def solution(df):
    # 1. Drop columns where more than half the values are missing
    #    isna().mean() gives the fraction of missing values per column
    col_missing = df.isna().mean()
    # ":" keeps all rows, the mask picks which columns to keep
    df = df.loc[:, col_missing <= 0.5]

    # 2. Drop rows where more than half the remaining values are missing
    #    axis=1 computes the fraction across each row instead of each column
    row_missing = df.isna().mean(axis=1)
    # the mask picks which rows to keep (all columns are kept)
    df = df.loc[row_missing <= 0.5].copy()

    # 3. Fill the remaining missing values column by column
    for col in df.columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            # numeric column: fill with the column mean
            df[col] = df[col].fillna(df[col].mean())
        else:
            # non-numeric column: fill with the most frequent value
            # mode() returns values sorted, so [0] is the first mode on ties
            mode = df[col].mode()
            if not mode.empty:
                df[col] = df[col].fillna(mode[0])

    # reset_index(drop=True) renumbers the rows 0, 1, 2, ...
    # and drop=True discards the old index instead of adding it as a column
    return df.reset_index(drop=True)