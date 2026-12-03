import numpy as np 

# Making assets' closing price list
btc = np.array([100, 105, 102, 110, 108, 115, 109, 118, 120, 116])
gold = np.array([100, 101, 102, 101, 103, 104, 103, 105, 106, 107])
spy = np.array([100, 102, 101, 104, 105, 107, 106, 109, 110, 112])

assets = np.array([btc, gold, spy]) # Assets list
assets_names = ["BTC", "Gold", "SPY"] # Assets name list

returns = [] # Empty list for return
for i in range(len(assets)):
  initial_price = assets[i, 0] # Showing assets initial price
  print(f"{assets_names[i]}: {initial_price}")
  final_price = assets[i, -1] # Showing assets final price
  print(f"{assets_names[i]}: {final_price}")
  
  simple_return = (assets[i, -1]-assets[i, 0])/assets[i, 0] # Calculating assets simple return
  returns.append(simple_return) # Adding simple return to the empty list
highest = np.argmax(returns) # Showing asset with highest return
lowest = np.argmin(returns) # Showing asset with lowest return
print(f"Highest return asset: {assets_names [highest]}")
print(f"Lowest return asset : {assets_names [lowest]}")
ranking = np.argsort(returns)[::-1] # Sorting asset with highest to lowest return
print("\n===== ASSET RANKING =====")
for i in ranking:
    print(f"{assets_names[i]}: {returns[i] * 100:.2f}%") # Showing assets rank

port_weight = np.array([0.5, 0.3, 0.2]) # Making portfolio weight list
port_weight_percent = port_weight*100 # Total weight in percent should be 100
port_returns = np.sum(np.array(returns)*port_weight) # Calculating portfolios return
print("\n===== PORTFOLIO WEIGHT =====")
for i in range(len(assets)): # Making portfolio summary
  print(f"Portfolio weight    : {assets_names[i]} {port_weight_percent[i]:.0f}%") # Showing asset name and weight
print(f"Portfolio returns   : {port_returns*100:.2f}%" # Showing portfolio return
