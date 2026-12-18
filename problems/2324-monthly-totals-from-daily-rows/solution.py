import pandas as pd


def monthly_totals(df):
    """Return month (YYYY-MM) and total for every month from the first to the last, zeros included."""
    df = df.copy()
    df["month"] = pd.to_datetime(df["date"], format="%Y-%m-%d").dt.to_period("M")
    totals = df.groupby("month")["amount"].sum()
    all_months = pd.period_range(totals.index.min(), totals.index.max(), freq="M")
    totals = totals.reindex(all_months, fill_value=0)
    new = pd.DataFrame({"month": totals.index.strftime("%Y-%m"), "total": totals.values})
    return new
