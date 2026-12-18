import pandas as pd

def solution(df, window):
    # TODO: complete the daily calendar, keep NaN for missing days, trailing calendar-window mean
    # sort by date and make it the index, so rows can be matched by day
    df = df.sort_values("date").set_index("date")

    # every calendar day from the first date to the last
    all_days = pd.date_range(df.index.min(), df.index.max(), freq = "D")

    # reindex rebuilds df so its rows follow all_days, matching by label:
    #   a day that exists in df keeps its row and value
    #   a day missing from df gets a new row with value NaN
    df = df.reindex(all_days)
    # reindex drops the index name, so set it back to "date"
    df.index.name = "date"

    # rolling(window) slides a window down the rows: for each row it takes
    # that row plus the (window - 1) rows before it, then .mean() averages them
    #   e.g. window=2: Jan 3's window is [Jan 2, Jan 3] = [20, NaN]
    # since every day now has a row, `window` rows = `window` calendar days,
    # so the window never jumps across a gap
    # NaN values in a window are skipped when taking the mean
    # min_periods=1: one available value is enough to give a mean
    #   (the default would need `window` values, so any window with a
    #   missing day would give NaN); a window with no values still gives NaN
    df["rolling_mean"] = df["value"].rolling(window, min_periods=1).mean()

    # reset_index() moves the dates from the index back into a "date" column
    # and numbers the rows 0, 1, 2, ...
    # no drop=True here: the index holds the actual dates, and drop=True
    # would throw them away, leaving no "date" column in the result
    return df.reset_index()