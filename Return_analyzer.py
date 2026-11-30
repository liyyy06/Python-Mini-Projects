import numpy as np

print("=====Return Analyzer=====")
price = np.array([100, 105, 103, 109, 118]) # Making list of asset's closing prices in 5 days

print("Initial price: ", price[0]) # Showing asset's initial price
print("Final price: ", price[-1]) # Showing asset's final price

simp_return = ((price[1:] - price[:-1])) / price[:-1] # Calculating asset's simple return using simple return formula
print("Simple return:")
for i in range(len(simp_return)):
    print(f"Period {i+1}: {simp_return[i]:.2%}") # Showing asset's simple return per period

total_ret = np.prod(1 + simp_return) - 1 # Calculating asset's simple return total
print(f"Total simple return: {total_ret:.2%}")

log_return = np.log(price[1:]/price[:-1]) # Calculating asset's log return using log return formula
print("Log return:")
for i in range(len(log_return)):
    print(f"Periode {i+1}: {log_return[i]:.5f}") # Showing asset's log return per period

ret_log = np.exp(np.sum(log_return)) - 1 # Calculating asset's log return total
print(f"Total return from log: {ret_log:.2%}")

print("Both methods produce the same result:", np.isclose(total_ret, ret_log)) # Checking return

if total_ret > 0: # If return more than 0,
    print("Performance: Profit") # Profit
elif total_ret < 0: # If return less than 0,
    print("Performance: Loss") # Loss
else: # If return is 0,
    print("Performance: -") # No profit or loss
