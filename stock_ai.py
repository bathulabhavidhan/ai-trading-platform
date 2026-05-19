import yfinance as yf
import matplotlib.pyplot as plt

# Download stock data
data = yf.download("AAPL", period="6mo")

# Print data
print(data.tail())

# Plot graph
plt.plot(data['Close'])

# Labels
plt.title("Apple Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")

# Show graph
plt.show()