import pandas as pd


def clean_products(df, keyword):
    """Split label into a tidy category and name, then keep rows whose name contains keyword."""
    df = df.copy()

    parts = df["label"].str.split(":", n=1, expand=True)

    df["category"] = parts[0].str.strip().str.lower()
    df["name"] = parts[1].str.replace("_", " ").str.strip().str.title()

    match = df["name"].str.contains(keyword, case=False, regex=False)

    return df.loc[match, ["sku", "category", "name"]]


