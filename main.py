import numpy as np

prices = np.loadtxt(
    "data/stock_prices.csv",
    delimiter=",",
    skiprows=1,
    usecols=1
)

highest_price = np.max(prices)
lowest_price = np.min(prices)
average_price = np.mean(prices)

daily_changes = np.diff(prices)

best_gain = np.max(daily_changes)
worst_loss = np.min(daily_changes)

percentage_returns = (daily_changes / prices[:-1]) * 100

volatility = np.std(percentage_returns)

window_size = 3
moving_averages = []

for i in range(len(prices) - window_size + 1):
    window = prices[i:i + window_size]
    moving_averages.append(np.mean(window))

moving_averages = np.array(moving_averages)

highest_day = np.argmax(prices) + 1
lowest_day = np.argmin(prices) + 1

start_price = prices[0]
end_price = prices[-1]
total_return = ((end_price - start_price) / start_price) * 100

trend = np.where(end_price > start_price, "Upward", "Downward or Flat")

print("\n" + "=" * 40)
print("NUMPY STOCK MARKET ANALYZER")
print("=" * 40)

print("\nStock Prices")
print(prices)

print("\nBasic Price Analysis")
print(f"Highest price: ${highest_price:.2f}")
print(f"Lowest price: ${lowest_price:.2f}")
print(f"Average price: ${average_price:.2f}")

print("\nDaily Changes")
print(daily_changes)
print(f"Best gain: ${best_gain:.2f}")
print(f"Worst loss: ${worst_loss:.2f}")

print("\nDaily Percentage Returns")
print(np.round(percentage_returns, 2))

print("\nRisk Analysis")
print(f"Volatility: {volatility:.2f}%")

print("\n3-Day Moving Average")
print(np.round(moving_averages, 2))

print("\nSummary")
print(f"Highest price day: Day {highest_day}")
print(f"Lowest price day: Day {lowest_day}")
print(f"Start price: ${start_price:.2f}")
print(f"End price: ${end_price:.2f}")
print(f"Total return: {total_return:.2f}%")
print(f"Overall trend: {trend}")
