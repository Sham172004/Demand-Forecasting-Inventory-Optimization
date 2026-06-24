# Retail Demand Forecasting using Machine Learning and Time Series Analysis

## Project Overview

This project develops an end-to-end retail demand forecasting solution using historical sales transactions from Corporación Favorita. The objective is to accurately predict future product demand and support inventory planning, supply chain optimization, and business decision-making.

The project combines traditional time-series forecasting techniques with machine learning models to identify demand patterns and generate future forecasts.

---

## Business Problem

Retail businesses frequently face inventory challenges due to uncertain demand patterns.

* Under-forecasting results in stockouts and lost revenue.
* Over-forecasting increases storage and inventory carrying costs.

The goal is to forecast future demand by leveraging:

* Historical sales trends
* Promotional campaigns
* Holiday effects
* Weekly and seasonal purchasing patterns

---

## Dataset Information

Dataset Source:

Corporación Favorita Grocery Sales Forecasting

Files Used:

* train.csv
* items.csv
* stores.csv
* holidays_events.csv
* transactions.csv
* oil.csv

Dataset Statistics:

* Total Sales Records: 125,497,040
* Stores: 54
* Products: 4,036
* Date Range: 2013-01-01 to 2017-08-15

Target Variable:

* Daily Demand

---

## Exploratory Data Analysis

Key Findings:

* Demand exhibits strong weekly seasonality.
* Weekend sales are significantly higher than weekday sales.
* Holiday periods increase customer purchasing activity.
* Promotions positively influence sales volume.
* Demand demonstrates an upward long-term trend.

---

## Statistical Analysis

### Correlation Analysis

Promotion activity showed a positive relationship with demand.

### Stationarity Testing

Augmented Dickey-Fuller Test:

Before Differencing:

* p-value = 0.0658

After Differencing:

* p-value < 0.001

Result:

The time series became stationary after first-order differencing.

### Seasonality Analysis

ACF and PACF plots revealed strong weekly seasonality patterns.

---

## Feature Engineering

Engineered Features:

### Calendar Features

* Year
* Quarter
* Month
* Week
* Day
* Day of Week
* Weekend Flag

### Demand History Features

* Lag 1
* Lag 7
* Lag 14
* Lag 30

### Rolling Statistics

* Rolling Mean (7)
* Rolling Mean (14)
* Rolling Mean (30)
* Rolling Std (7)
* Rolling Std (14)

### Promotion Features

* Promotion Count
* Promotion Day Flag

### Cyclical Encoding

* Month Sin/Cos
* Day-of-Week Sin/Cos

---

## Models Developed

### ARIMA (5,1,1)

MAE: 159,997

RMSE: 222,599

MAPE: 34.08%

### SARIMA (5,1,1)(1,1,1,7)

MAE: 168,960

RMSE: 219,743

MAPE: 39.46%

### Random Forest Regressor

MAE: 79,299

RMSE: 123,646

MAPE: 32.35%

---

## Model Comparison

| Model         | MAE     | RMSE    | MAPE   |
| ------------- | ------- | ------- | ------ |
| ARIMA         | 159,997 | 222,599 | 34.08% |
| SARIMA        | 168,960 | 219,743 | 39.46% |
| Random Forest | 79,299  | 123,646 | 32.35% |

Best Performing Model:

Random Forest Regressor

---

## Feature Importance

Top Predictive Features:

1. Lag 7
2. Lag 14
3. Lag 1
4. Rolling Mean 7
5. Day of Month
6. Day-of-Week Encoding
7. Weekend Indicator

The results confirm that historical demand and weekly seasonality are the strongest drivers of future sales.

---

## Forecast Results

90-Day Demand Forecast Generated

Forecast Statistics:

* Average Forecast Demand: 621,990
* Maximum Forecast Demand: 890,803
* Minimum Forecast Demand: 470,600

The forecast successfully captures recurring weekly demand fluctuations and seasonal behavior.

---

## Business Recommendations

* Increase inventory allocation before weekends.
* Plan stock replenishment around holiday periods.
* Use promotions strategically to stimulate demand.
* Deploy Random Forest forecasting for operational planning.
* Continuously retrain the model using new sales data.

---

## Technology Stack

Python

Pandas

NumPy

Matplotlib

Scikit-Learn

Statsmodels

Jupyter Notebook

---

## Repository Structure

```text
Retail-Demand-Forecasting/
│
├── data/
├── notebooks/
├── reports/
├── images/
├── README.md
└── requirements.txt
```

---

## Future Improvements

* XGBoost Forecasting
* LightGBM Forecasting
* Prophet Forecasting
* LSTM Deep Learning Models
* Store-Level Demand Forecasting
* Product-Level Demand Forecasting

---

## Project Outcome

Successfully analyzed 125M+ retail sales records, identified key demand drivers, engineered advanced forecasting features, compared statistical and machine learning approaches, and generated actionable demand forecasts for inventory optimization.
