import numpy as np

print("Does Bitcoin's sensitivity to Ethereum change during extreme market movements?")
# BTC and ETH closing price in 30 days
btc_prices = np.array([
    67000, 67200, 67500, 67300, 67800,
    68100, 67900, 68400, 68200, 68700,
    69000, 68600, 69200, 68800, 69500,
    70100, 70700, 71300, 72000, 72800,
    72200, 71400, 70500, 69800, 69000,
    69500, 70100, 69700, 70400, 71000
])
eth_prices = np.array([
    3500, 3510, 3530, 3520, 3540,
    3560, 3550, 3570, 3560, 3590,
    3610, 3580, 3620, 3590, 3640,
    3690, 3740, 3800, 3860, 3930,
    3870, 3790, 3700, 3630, 3550,
    3590, 3650, 3620, 3680, 3740
])

# Calculating assets simple return
btc_simple_return = (btc_prices[1:]-btc_prices[:-1])/btc_prices[:-1]
eth_simple_return = (eth_prices[1:]-eth_prices[:-1])/eth_prices[:-1]

# Calculating sensitivity
slope = np.cov(btc_simple_return, eth_simple_return)[0,1]/np.var(eth_simple_return, ddof=1)
print(f"\nEvery 1 percentage point return changes on ETH, sensitivity of BTC  {slope:.4f} percentage point")

# Return change estimation
btc_30_return = slope*(eth_simple_return[-1])
print(f"\nBTC return changes estimation on day 30: {btc_30_return*100:.3f}%")

#BTC return value estimation
btc_30_return_value = (btc_simple_return[-1] + slope*(eth_simple_return[-1]-eth_simple_return[-2]))
print(f"\n BTC Return value estimation on day 30: {btc_30_return_value*100:.3f}%")

print("\n=== Regression Model ===") # Creating model
btc_return_mean = np.mean(btc_simple_return)
eth_return_mean = np.mean(eth_simple_return)
intercept = btc_return_mean - slope*eth_return_mean # When ETH return = 0
print(f"Model: {intercept:4f} + {slope:4f}X") # Showing model

print(f"BTC return on day 30 estimation using model: {intercept+slope*eth_simple_return[-1]:.4f}")

# Error analysis
print("Model Error Analysis")
residual = btc_simple_return[-1]-(intercept+slope*eth_simple_return[-1])
print(f"Residual: {residual:.4f}")

# Shock analysis, threshold 0.015 for positive and -0.015 for negative
btc_positive_shock = btc_simple_return[eth_simple_return > 0.015]
eth_positive_shock = eth_simple_return[eth_simple_return > 0.015]
btc_negative_shock = btc_simple_return[eth_simple_return < -0.015]
eth_negative_shock = eth_simple_return[eth_simple_return < -0.015] 

normal_mask = (eth_simple_return >= -0.015) & (eth_simple_return <= 0.015)  
btc_normal_shock = btc_simple_return[normal_mask]
eth_normal_shock = eth_simple_return[normal_mask]

print(f"\nThreshold 1.5%")
print("\nPositive Shock:", len(eth_positive_shock))
print("Negative Shock:", len(eth_negative_shock))
print("Normal Market:", len(eth_normal_shock))

# Calculating mean
btc_mean_positive = np.mean(btc_positive_shock)
btc_mean_negative = np.mean(btc_negative_shock)
eth_mean_positive = np.mean(eth_positive_shock)
eth_mean_negative = np.mean(eth_negative_shock)
btc_mean_normal = np.mean(btc_normal_shock)
eth_mean_normal = np.mean(eth_normal_shock)

# Printing result
print(f"\nPositive shock")
print(f"BTC return mean: {btc_mean_positive*100:.3f}%")
print(f"ETH return mean: {eth_mean_positive*100:.3f}%")

print(f"\nNegative shock")
print(f"BTC return mean: {btc_mean_negative*100:.3f}%")
print(f"ETH return mean: {eth_mean_negative*100:.3f}%")

print(f"\nNormal market")
print(f"BTC return mean: {btc_mean_normal*100:.3f}%")
print(f"ETH return mean: {eth_mean_normal*100:.3f}%")
