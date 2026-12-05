from numpy import diff, array

# List of BTC price and Portfolio
x = array([100, 120]) # BTC
y = array([500, 560]) # PORTFOLIO

delta_x = diff(x) # Calculating difference of BTC prices in 2 days
delta_y = diff(y) # Calculating difference of portfolio in 2 days
slope = (delta_y / delta_x).item() # Calculating slope or beta
# Showing 4 scenarios that might happen
if delta_x > 0 and delta_y > 0:
    print(f"Every $1 increase in BTC, portfolio value will increase by ${slope}")
elif delta_x > 0 and delta_y < 0:
    print("Every $1 increase in BTC, portfolio value will decrease by ${slope}")
elif delta_x < 0 and delta_y > 0:
    print("Every $1 decrease in BTC, portfolio value will increase by ${slope}")
elif delta_x < 0 and delta_y < 0:
    print("Every $1 decrease in BTC, portfolio value will decrease by ${slope}")

def f(x): # Making function
    return x**2

x = 4
h = 0.1 # Difference

forward_diff = (f(x+h) - f(x))/h # Calculating forward difference
backward_diff = (f(x) - f(x-h))/h # Calculating backward difference
central_diff = (f(x+h) - f(x-h))/(2*h) # Calculating central difference

# Showing estimate of difference
print("Forward difference: ", round(forward_diff, 2)) 
print("Backward difference: ", round(backward_diff, 2))
print("Central difference: ", round(central_diff, 2))
