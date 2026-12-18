import pandas as pd


def top_products_per_store(df, n):
    """Return each store's n best-selling products, sorted as described."""
    ordered = df.sort_values(["store", "units", "product"], ascending = [True, False, True])
    top = ordered.groupby("store").head(n)
    return top
