import pandas as pd
import numpy as np

def add_order_columns(df, country_names):
    # work on a copy so the caller's df keeps only its four columns
    df = df.copy()

    # multiplies row by row: quantity[i] * unit_price[i]
    df["total"] = df["quantity"] * df["unit_price"]

    # np.where(condition, value_if_true, value_if_false), row by row
    # >= 100 so that a total of exactly 100 counts as "large"
    df["size"] = np.where(df["total"] >= 100, "large", "small")

    # map() looks up each code in the dictionary;
    # codes that aren't keys give NaN, which fillna() replaces with "Other"
    df["country"] = df["country_code"].map(country_names).fillna("Other")

    return df
