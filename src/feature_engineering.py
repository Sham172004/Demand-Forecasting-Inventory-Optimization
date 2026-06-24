import numpy as np


def create_lag_features(df):

    df["lag_1"] = df["daily_demand"].shift(1)
    df["lag_7"] = df["daily_demand"].shift(7)
    df["lag_14"] = df["daily_demand"].shift(14)
    df["lag_30"] = df["daily_demand"].shift(30)

    return df


def create_rolling_features(df):

    df["rolling_mean_7"] = (
        df["daily_demand"]
        .rolling(7)
        .mean()
    )

    df["rolling_mean_14"] = (
        df["daily_demand"]
        .rolling(14)
        .mean()
    )

    df["rolling_mean_30"] = (
        df["daily_demand"]
        .rolling(30)
        .mean()
    )

    df["rolling_std_7"] = (
        df["daily_demand"]
        .rolling(7)
        .std()
    )

    df["rolling_std_14"] = (
        df["daily_demand"]
        .rolling(14)
        .std()
    )

    return df


def create_cyclical_features(df):

    df["month_sin"] = np.sin(
        2 * np.pi * df["month"] / 12
    )

    df["month_cos"] = np.cos(
        2 * np.pi * df["month"] / 12
    )

    dow = df["date"].dt.dayofweek

    df["dow_sin"] = np.sin(
        2 * np.pi * dow / 7
    )

    df["dow_cos"] = np.cos(
        2 * np.pi * dow / 7
    )

    return df