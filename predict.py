import yfinance as yf
import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Get data
data = yf.download("AAPL", period="1y")

# Create day numbers
data["Days"] = np.arange(len(data))

# Train AI
X = data[["Days"]]
y = data["Close"]

model = LinearRegression()
model.fit(X, y)

# Predict next day
future_day = [[len(data)+1]]
prediction = model.predict(future_day)

print("Predicted Price:", prediction[0])