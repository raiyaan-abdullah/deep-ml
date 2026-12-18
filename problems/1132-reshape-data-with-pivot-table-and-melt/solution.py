import pandas as pd

def solution(df):
    # 1. long -> wide: one row per date, one column per product
    #    aggfunc="sum" adds up repeated (date, product) pairs
    #    fill_value=0 puts 0 where a date has no sales for a product
    wide = df.pivot_table(index="date", columns="product", values="sales", aggfunc="sum", fill_value=0)

    # move "date" out of the index and back into a regular column
    wide = wide.reset_index()

    # 2. wide -> long: each product column becomes rows again
    #    id_vars="date" stays as is; the column names go into "product",
    #    and the cell values go into "sales"
    long = wide.melt(id_vars="date", var_name="product", value_name="sales")

    # sort by date then product, and renumber the rows 0, 1, 2, ...
    # drop=True discards the old index instead of adding it as a column
    long = long.sort_values(["date", "product"]).reset_index(drop=True)

    return long