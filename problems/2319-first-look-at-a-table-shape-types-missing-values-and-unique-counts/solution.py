import pandas as pd

def first_look(df):
    # functions that reduce many values to one (sum, mean, max, nunique, count...)
    # use axis=0 by default: they work DOWN each column and give one result
    # per column ("collapse the rows")
    #   axis=1 works ACROSS each row instead and gives one result per row
    #   e.g. df.isna().mean() -> fraction missing per column
    #        df.isna().mean(axis=1) -> fraction missing per row
    # element-wise functions (isna, fillna, abs, round) have no direction:
    # they work on every cell and return a table of the same shape
    # cumsum and rolling also go down each column, but return one value per row
    # indexing follows its own rules: df[bool_series] filters ROWS,
    # df["name"] picks a COLUMN, and df.loc[:, mask] filters columns

    # (number of rows, number of columns)
    shape = df.shape

    summary = pd.DataFrame({
        # column names, in the same order as df
        "column": list(df.columns),
        # str() turns each dtype into text, e.g. "int64", "object"
        "dtype": [str(t) for t in df.dtypes],
        # isna() marks missing values as True; sum() counts the Trues per column
        "missing": df.isna().sum().tolist(),
        # nunique() counts different values per column, skipping missing ones
        # (so a column where every value is missing gives 0)
        "unique": df.nunique().tolist(),
    })

    return shape, summary