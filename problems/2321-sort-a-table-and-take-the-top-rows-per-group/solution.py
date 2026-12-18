import pandas as pd

def top_products_per_store(df, n):
    # sort by all three rules at once:
    #   store A to Z, units largest first, product A to Z for ties
    # ascending takes one True/False per column, in the same order
    # sort_values returns a new DataFrame, so df itself is not changed
    ordered = df.sort_values(["store", "units", "product"], ascending=[True, False, True])

    # head(n) on a groupby keeps the first n rows of each store,
    # in the order they already have, so it keeps the top n
    # a store with fewer than n rows keeps all of them
    top = ordered.groupby("store").head(n)

    # only these three columns, in this order
    return top[["store", "product", "units"]]


