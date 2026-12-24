import numpy as np

print("===== Drawdown Calculator =====")
def drawdown(percent):
    return((percent/100))

capital = float(input("Please input your capital: $"))
percent = float(input("Input drawndown(%): "))
dd_dec = drawdown(percent)

remain = capital - (capital*dd_dec)
print(f"\nRemaining capital: ${remain}")
be = (capital - remain)/remain
print(f"Need profit: {be*100}%")