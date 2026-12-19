import pandas as pd

def clean_products(df, keyword):
    # work on a copy so the caller's df keeps only its two columns
    df = df.copy()

    # split each label at the colon into two columns: 0 = before, 1 = after
    # n=1 splits at the first colon only; expand=True gives a DataFrame
    # instead of a column of lists
    parts = df["label"].str.split(":", n=1, expand=True)

    # category: remove surrounding spaces, then lower case
    df["category"] = parts[0].str.strip().str.lower()

    # name: underscores -> spaces first, then strip, then title case
    # (strip after replace, so an underscore at the edge doesn't leave a space)
    df["name"] = parts[1].str.replace("_", " ").str.strip().str.title()

    # True where name contains the keyword, ignoring upper/lower case
    # regex=False treats the keyword as plain text, not a pattern
    match = df["name"].str.contains(keyword, case=False, regex=False)

    # .loc[rows, columns]: matching rows, the three columns in order
    return df.loc[match, ["sku", "category", "name"]]