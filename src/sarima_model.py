from statsmodels.tsa.statespace.sarimax import SARIMAX


def train_sarima(train):

    model = SARIMAX(
        train,
        order=(5,1,1),
        seasonal_order=(1,1,1,7)
    )

    fitted_model = model.fit()

    return fitted_model