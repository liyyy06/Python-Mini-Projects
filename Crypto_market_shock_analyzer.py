import numpy as np

print("===== CRYPTO MARKET SHOCK ANALYZER =====")
# List of BTC's closing price in 12 days
btc_prices = np.array([
    67000, 67500, 67200, 68000,
    68600, 68100, 69000, 69700,
    69300, 70100, 70800, 70400
])

# List of ETH's closing prices in 12 days
eth_prices = np.array([
    3500, 3540, 3520, 3580,
    3610, 3570, 3650, 3690,
    3660, 3720, 3780, 3750
])

assets = np.array([btc_prices, eth_prices]) # Combining BTC and ETH closing prices list
assets_name = np.array(["BTC", "ETH"]) # List of assets name

btc_simple_return = (btc_prices[1:]-btc_prices[:-1])/btc_prices[:-1] # Calculating BTC simple return
eth_simple_return = (eth_prices[1:]-eth_prices[:-1])/eth_prices[:-1] # Calculating ETH simple return

slope = (np.cov(btc_simple_return, eth_simple_return)[0,1])/np.var(eth_simple_return, ddof=1) # Calculating BTC sensitivity to ETH
print(f"Every change 1% on ETH return, BTC will react : {slope:.4f}%")

print("\n=== BTC changes to ETH small changes estimation ===")
print(f"Reference : day2")
# day 2 price
btc_day2 = slope*(eth_simple_return[1]-eth_simple_return[0])
print(f"BTC return changes on day 2 estimation : {btc_day2}")

btc_2 = btc_simple_return[0] + slope*(eth_simple_return[1]-eth_simple_return[0])
print(f"BTC return on day 2 estimation : {btc_2}")

print("\n=== Regression Model ===") # Making linear regression model
btc_mean = np.mean(btc_simple_return) # Calculating BTC return mean
eth_mean = np.mean(eth_simple_return) # Calculating ETH return mean
intercept = btc_mean - slope*eth_mean # Calculating intercept (when ETH=0)
print(f"Model: Y = {intercept} + {slope}X") # Model
hari_2 = intercept + slope*eth_simple_return[1] # Using the model for day 2 return estimatoon
print(f"BTC day 2 return estimation using regression model : {hari_2}")

print("\n === Residual Analysis ===") # Checking residual (difference)
residual = btc_simple_return[1]-hari_2 # Actual return - estimation return
print(residual) # Showing residual
