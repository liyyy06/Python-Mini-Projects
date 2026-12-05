import numpy as np

# List of BTC closing prices in 12 days
btc_prices = np.array([
    67000, 67500, 67200, 68000,
    68600, 68100, 69000, 69700,
    69300, 70100, 70800, 70400
])

# List of ETH closing prices in 12 days
eth_prices = np.array([
    3500, 3540, 3520, 3580,
    3610, 3570, 3650, 3690,
    3660, 3720, 3780, 3750
])

assets_price = np.array([btc_prices, eth_prices]) # Combining list of BTC and ETH closing pricea
assets_name = np.array(["BTC", "ETC"]) # List of assets name

covariance = np.cov(eth_prices, btc_prices, ddof=1)[0,1] # Calculating covariance (How far the price spreads from its mean)
if covariance > 0: # If covariance more than 0, the assets move to same direction
    print("BTC and ETH move to same direction")
elif covariance < 0: # If covariance less than 0, covariance move to opposite direction
    print("BTC and ETH move to opposite direction")

slope = (np.cov(eth_prices, btc_prices, ddof=1)[0,1])/np.var(eth_prices) # Calculating slope or beta
print(f"Every $1 change in BTC, sensitivity to ETH is {slope:.4f}") # Showing sensitivity of BTC to ETH
