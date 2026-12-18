import pandas as pd

def add_date_parts(df, start, end):
    # work on a copy so the caller's date columns stay as text
    df = df.copy()

    # text -> real datetime; format= tells pandas the exact layout,
    # so it doesn't have to guess
    df["order_date"] = pd.to_datetime(df["order_date"], format="%Y-%m-%d")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="%Y-%m-%d")

    # .dt gives access to the parts of each date
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month
    # day_name() gives the English weekday name, e.g. "Monday"
    df["weekday"] = df["order_date"].dt.day_name()

    # subtracting two dates gives a time difference (Timedelta);
    # .dt.days turns it into a whole number of days
    df["days_to_ship"] = (df["ship_date"] - df["order_date"]).dt.days

    # last step: keep orders from start to end, both days included
    # between() includes both ends by default
    in_period = df["order_date"].between(pd.to_datetime(start), pd.to_datetime(end))

    # .loc[rows, columns]: the rows in the period, columns in the required order
    cols = ["order_id", "order_date", "ship_date", "year", "month", "weekday", "days_to_ship"]
    return df.loc[in_period, cols]