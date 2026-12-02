import numpy as np
from itertools import combinations

# Making assets' prices list
btc = np.array([100, 105, 102, 110, 108, 115, 109, 118, 120, 116])
gold = np.array([100, 101, 102, 101, 103, 104, 103, 105, 106, 107])
spy = np.array([100, 102, 101, 104, 105, 107, 106, 109, 110, 112])

weight = np.array([0.5, 0.3, 0.2]) # Making list of assets weight

# Making assets list
assets = np.array([
    btc,
    gold,
    spy
])

total_return = [] # Empty list for assets return

assets_names = ["BTC", "Gold", "SPY"] # List for assets name

# Showing assets initial price
for i in range(len(assets)):
    print(f"{assets_names[i]} : {assets[i,0]}")

for i in range(len(assets)):
    log_return = np.log(assets[i, 1:]/assets[i, :-1]) # Calculating assets' log return
    ret_cum_log = np.exp(np.sum(log_return)) - 1 # Calculating cumulative log return
    print(f"Return {assets_names[i]} : {ret_cum_log:.2%}")
    total_return.append(ret_cum_log) # Adding cumulative log return to empty list

total_cum_ret= np.sum(total_return * weight) # Calculating total cumulative log return
print(f"Total cummulative return: {total_cum_ret:.2%}")

print("=" * 40)
cov_matrix = np.cov(assets, ddof=1) # Calculating 3 assets covariance
cor_matrix = np.corrcoef(assets) # Calculating 3 assets correlation
print("Covariance: ")
print(cov_matrix) # Showing assets covariance
print("Correlation: ")
print(cor_matrix) # Showing assets correlation
print("=" * 40)

for i,j in combinations(range(len(assets)), 2): # Making combination of 2 assets
    cov = np.cov(assets[i], assets[j], ddof=1)[0,1] # Calculating 2 assets covariance
    cor = np.corrcoef(assets[i], assets[j])[0,1] # Calculating 2 assets correlation

    print(f"{assets_names[i]} vs {assets_names[j]}") # Showing 2 assets name
    print(f"Covariance: , {cov:.6f}") # Showing covariance
    print(f"Correlation: , {cor:.4f}") # Showing correlation

    if cor > 0.7: # If the correlation more than 0.7,
        print("Strong Positive") # Assets have strong positive correlation
    elif cor > 0: # If the correlation more than 0 and less than 0.7,
        print("Weak Positive") # Assets have weak positive correlation
    elif cor < -0.7: # If the correlation less than -0.7,
        print("Strong Negative") # Assets have strong negative correlation
    elif cor < 0: # If the correlation less than 0 and more than -0.7,
        print("Weak Negative") # Assets have weak negative correlation
    else: # If the correlation is 0,
        print("No Linear Correlation") # Assets have no linear correlation
    print("=" * 40)
