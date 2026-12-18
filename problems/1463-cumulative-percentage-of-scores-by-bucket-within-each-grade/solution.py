import pandas as pd

def solution(df):
    # work on a copy so the caller's DataFrame isn't modified
    df = df.copy()

    # 10-point buckets labelled by their lower edge: 73 -> 70, 100 -> 100
    df["bucket"] = (df["score"] // 10) * 10

    # count students per (grade, bucket); size() counts rows in each group
    # groupby sorts the keys, so buckets come out in ascending order per grade
    # reset_index(name="count") turns the result back into a DataFrame
    #   size() returns a Series: grade and bucket are in its (two-level) index,
    #   and the counts are its values, with no column name
    #   reset_index() moves grade and bucket out into regular columns
    #   and gives the rows a fresh 0, 1, 2, ... index
    #   name="count" names the column holding the counts
    counts = df.groupby(["grade", "bucket"]).size().reset_index(name="count")

    # running total of students within each grade, bucket by bucket
    running = counts.groupby("grade")["count"].cumsum()

    # total students in each grade, repeated on every row of that grade
    total = counts.groupby("grade")["count"].transform("sum")

    counts["cum_pct"] = (running / total * 100).round(2)

    # sort by grade then bucket, and renumber the rows 0, 1, 2, ...
    # drop=True discards the old index instead of adding it as a column
    counts = counts.sort_values(["grade", "bucket"]).reset_index(drop=True)
    return counts[["grade", "bucket", "count", "cum_pct"]]