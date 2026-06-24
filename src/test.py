import joblib

model = joblib.load(
    "models/final_forecasting_model.pkl"
)

print(type(model))