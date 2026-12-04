import numpy as np

days = np.array([1, 2, 3, 4, 5, 6, 7]) # Days of investation list

# List of btc closing prices in 7 days
btc_price = np.array([
    60000,
    61200,
    60800,
    62500,
    63000,
    62100,
    64000
])
h=1 # Total asset = 1

print("\n===== SLOPE ANALYZER =====") # Calculating slope/beta
for i in range(6):
    slope = np.diff(btc_price) / np.diff(days) # Dividing difference of closing price by days
    print(f"Periode {i+1}: {slope[i]}") # Showing the slope per period

print("\n===== FINITE DIFFERENCE ANALYZER =====") # Calculating price difference estimation
print("===== Forward Difference =====") # Using forward difference formula
for i in range(len(btc_price)-1):
    forward_diff = btc_price[i+1]-btc_price[i] # Closing price day (1+1) - closing price day 1 (6 loops) 
    print(f"Day {i}: {forward_diff}")

print("\n===== Backward Difference =====") # Using backward difference formula
for i in range(1, len(btc_price)):
    backward_diff = btc_price[i]-btc_price[i-1] # Closing price day 2 - closing price day (2-1) (6 loops)
    print(f"Day {i}: {backward_diff}")

print("\n===== Central Difference =====") # Using central difference formula
for i in range(1, len(btc_price)-1):
    central_diff = (btc_price[i+1]-btc_price[i-1])/2 # Closing price day (1+1) - closing price day 0 (no data)
    print(f"Day {i}: {central_diff}")

print("\n===== TAYLOR ESTIMATION =====") # Calculating price estimation
print(f"Current BTC price: {btc_price[-1]}") # Using final price
price = btc_price[-1]
derivative = btc_price[-1]-btc_price[5] # Calculating price difference on day 6 and 7
h = 1
estimated = price + derivative * h # Using price on day 7 + difference price on day 6 and 7 * total asset
print(f"Estimated BTC price on day 8: {estimated}") # Showing the estimated price on day 8
