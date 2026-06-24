import joblib


def save_model(model, filepath):

    joblib.dump(
        model,
        filepath
    )


def load_model(filepath):

    model = joblib.load(
        filepath
    )

    return model