import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import joblib
import os

# 1. Load Data
print("Loading data...")
housing = fetch_california_housing(as_frame=True)
X = housing.data
y = housing.target

# 2. Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Train Model
# We use RandomForest as suggested in Chapter 2 of the book
print("Training RandomForestRegressor...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Evaluate
predictions = model.predict(X_test)
mse = mean_squared_error(y_test, predictions)
print(f"Model MSE: {mse}")

# 5. Save Model
# Ensure the model directory exists
if not os.path.exists('../model'):
    os.makedirs('../model')

joblib.dump(model, '../model/housing_model.pkl', compress=3)
print("Model saved to model/housing_model.pkl")