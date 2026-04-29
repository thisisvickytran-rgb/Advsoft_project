import matplotlib.pyplot as plt
...
... prices = [
... 81.94, 83.01, 83.11, 84.54, 85.3, 85.62, 83.35, 83.48, 83.3,
... 83.1, 83.95, 81.38, 76.37, 77.03, 77.73, 79.7999, 79.21,
... 78.0, 74.84, 75.5, 77.5
... ]
...
... x = list(range(1, len(prices) + 1))
...
... plt.plot(x, prices)
... plt.title("SCHW Closing Price")
... plt.xlabel("Trading Day")
... plt.ylabel("Closing Price")
... plt.show()
...
