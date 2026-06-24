from statsmodels.tsa.arima.model import ARIMA


def train_arima(train):

    model = ARIMA(
        train,
        order=(5,1,1)
    )

    fitted_model = model.fit()

    return fitted_model