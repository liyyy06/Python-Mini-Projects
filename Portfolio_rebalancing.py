import numpy as np

print("===== PORTFOLIO REBALANCING SIMULATOR =====")
assets_name = np.array(["BTC", "Gold", "SPY"]) # List of assets name

initial_prices = np.array([100, 100, 100]) # List of assets initial price
current_prices = np.array([120, 110, 105]) # List of assets current price

quantities = np.array([50, 30, 20]) # List of assets quantities
target_weights = np.array([0.5, 0.3, 0.2]) # Target weights
value = [] # Empty list for portfolio value

print("\n===== Assets Price =====")
# Showing assets initial and current price
for i in range(len(current_prices)): 
    print(f"{assets_name[i]}:")
    print(f"Initial price: {initial_prices[i]}")
    print(f"Current price: {current_prices[i]}")

print("\n===== Current Value =====")
# Showing assets current value
for i in range(len(initial_prices)):
    current_value = current_prices*quantities 
    print(f"{assets_name[i]}: {current_prices[i] *quantities[i]}")
    value.append(current_value)
    port_value = np.sum(current_value) # Portfolio value = the sum of current assets value
print(f"Portfolio value: {port_value}") # Showing portfolio value

print("\n===== Target Weights =====")
for i in range(len(target_weights)): # Showing target weights
    print(f"{assets_name[i]}: {target_weights[i]}")

print("\n===== Target Value =====")
for i in range(len(target_weights)): # Showing target value
    target_value = port_value*target_weights
    print(f"{assets_name[i]}: {target_value[i]}")
    
print("\n===== Rebalancing Amount =====")
for i in range(len(initial_prices)): # Rebalancing
    trade = np.abs(target_value - current_value) # Calculating difference from target value and current value
    if trade[i] > 0: # If the difference more than 0
        print(f"{assets_name[i]}: Buy {trade[i]}") # User should buy
    elif trade[i] < 0:# If the difference less than 0
        print(f"{assets_name[i]}: Sell {trade[i]}") # User should buy
    else: # If the difference is 0
        print(f"{assets_name[i]}: No transaction") # No transaction
    
