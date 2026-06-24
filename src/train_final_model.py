import pandas as pd
import numpy as np
import joblib

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_percentage_error

# ==================================================
# Load Data
# ==================================================

df = pd.read_csv(
    "data/processed/feature_engineered_dataset.csv"
)

# ==================================================
# Drop rows created by lag features
# ==================================================

df = df.dropna()

# ==================================================
# Features
# ==================================================

drop_cols = [
    "date",
    "daily_demand",
    "type",
    "day_of_week"
]

X = df.drop(columns=drop_cols)

y = df["daily_demand"]

# ==================================================
# Train Test Split
# ==================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    shuffle=False,
    test_size=0.20
)

# ==================================================
# Train Model
# ==================================================

rf_model = RandomForestRegressor(
    n_estimators=300,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)

# ==================================================
# Predictions
# ==================================================

preds = rf_model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
rmse = np.sqrt(
    mean_squared_error(y_test, preds)
)
mape = mean_absolute_percentage_error(
    y_test,
    preds
)

print(f"MAE  : {mae:,.2f}")
print(f"RMSE : {rmse:,.2f}")
print(f"MAPE : {mape:.4f}")

# ==================================================
# Save Model
# ==================================================

joblib.dump(
    rf_model,
    "models/final_forecasting_model.pkl"
)

print("\nModel Saved Successfully")