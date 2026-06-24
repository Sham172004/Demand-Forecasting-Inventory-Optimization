import pandas as pd


def load_data(filepath):
    df = pd.read_csv(filepath)
    return df


def clean_data(df):

    df["date"] = pd.to_datetime(df["date"])

    df["holiday_flag"] = (
        df["holiday_flag"]
        .fillna(0)
        .astype(int)
    )

    return df


def create_date_features(df):

    df["year"] = df["date"].dt.year
    df["quarter"] = df["date"].dt.quarter
    df["month"] = df["date"].dt.month
    df["week"] = df["date"].dt.isocalendar().week.astype(int)
    df["day"] = df["date"].dt.day
    df["day_of_week"] = df["date"].dt.day_name()

    df["is_weekend"] = (
        df["date"].dt.dayofweek >= 5
    ).astype(int)

    return df