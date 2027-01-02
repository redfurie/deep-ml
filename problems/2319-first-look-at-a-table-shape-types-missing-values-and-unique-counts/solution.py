import pandas as pd


def first_look(df):
    """Return (shape, summary) where summary has one row per column of df."""
    shape = df.shape
    rows = [
        {
            'column':col,
            'dtype' : str(df[col].dtype),
            'missing': int(df[col].isna().sum()),
            'unique' : df[col].nunique(dropna=True)
        }
        for col in df.columns
    ]
    summary = pd.DataFrame(rows, columns=["column", "dtype", "missing", "unique"])
    return shape, summary

