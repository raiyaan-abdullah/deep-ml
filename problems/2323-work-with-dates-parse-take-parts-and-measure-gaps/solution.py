import pandas as pd


def add_date_parts(df, start, end):
    """Parse the date columns, add year, month, weekday and days_to_ship, keep orders in [start, end]."""
    df = df.copy()

    df["order_date"] = pd.to_datetime(df["order_date"], format = "%Y-%m-%d")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format = "%Y-%m-%d")

    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    df["weekday"] = df["order_date"].dt.day_name()

    df["days_to_ship"] = (df["ship_date"] - df["order_date"]).dt.days

    in_period = df["order_date"].between(pd.to_datetime(start), pd.to_datetime(end))
    cols = ["order_id", "order_date", "ship_date", "year", "month", "weekday", "days_to_ship"]

    return df.loc[in_period, cols]
