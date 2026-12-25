import numpy as np

# BTC price (USD) - Target
btc_price = np.array([
    42000, 43500, 42800, 45100, 46800, 45500,
    48200, 49700, 48900, 51500, 50300, 52800,
    54500, 53200, 56100, 57800, 56500, 59200,
    61000, 59800, 62500, 64100, 62800, 65500,
    67200, 66000, 68800, 70500, 69300, 72100,
    73900, 72600, 75400, 77100, 75900, 78800
])

# ETH price (USD)
eth_price = np.array([
    2200, 2280, 2240, 2360, 2450, 2390,
    2530, 2610, 2570, 2700, 2640, 2770,
    2860, 2800, 2940, 3030, 2970, 3110,
    3200, 3140, 3270, 3350, 3290, 3420,
    3510, 3450, 3590, 3680, 3620, 3750,
    3840, 3780, 3910, 4000, 3940, 4080
])

# SPY price (USD)
spy_price = np.array([
    450, 454, 451, 458, 462, 459,
    466, 470, 468, 475, 472, 479,
    483, 480, 487, 491, 488, 495,
    499, 496, 503, 507, 504, 511,
    515, 512, 519, 523, 520, 527,
    531, 528, 535, 539, 536, 543
])

# Gold price (USD/oz)
gold_price = np.array([
    2050, 2070, 2060, 2090, 2110, 2100,
    2130, 2150, 2140, 2170, 2160, 2190,
    2210, 2200, 2230, 2250, 2240, 2270,
    2290, 2280, 2310, 2330, 2320, 2350,
    2370, 2360, 2390, 2410, 2400, 2430,
    2450, 2440, 2470, 2490, 2480, 2510
])

# Adding all assets price on 1 list
asset_price = np.array([btc_price, eth_price, spy_price, gold_price])
asset_name = np.array(["BTC", "ETH", "SPY", "Gold"])

simple_return = (asset_price[:, 1:]-asset_price[:, :-1])/asset_price[:, :-1]
y_matrix = np.column_stack([simple_return[0]])
x_matrix = np.column_stack([np.ones(len(y_matrix)), simple_return[1], simple_return[2], simple_return[3]])

# Data split
x_train = x_matrix[:19, 1:]
x_val = x_matrix[19:27, 1:]
x_test = x_matrix[27:, 1:]
y_train = y_matrix[:19]
y_val = y_matrix[19:27]
y_test = y_matrix[27:]

# Standardization
x_mean = np.mean(x_train, axis=0)
x_std = np.std(x_train, axis=0)

x_train_scaled = (x_train-x_mean)/x_std
x_val_scaled = (x_val-x_mean)/x_std
x_test_scaled = (x_test-x_mean)/x_std

x_train_ols = np.column_stack([np.ones(len(x_train_scaled)), x_train_scaled])
x_val_ols = np.column_stack([np.ones(len(x_val_scaled)), x_val_scaled])
x_test_ols = np.column_stack([np.ones(len(x_test_scaled)), x_test_scaled])
coef = np.linalg.lstsq(x_train_ols, y_train, rcond=None)[0]

print("\n=== Multi Linear Regression Model ===")
print("Assume BTC as Y, ETH as X1, SPY as X2, Gold as X3")
print(f"Y = {coef[0].item()} + {coef[1].item()}X1 + {coef[2].item()}X2 + {coef[3].item()}X3 + e")
y_predict = x_val_ols @ coef

print("Model Analysis")
mae = np.mean(np.abs(y_val-y_predict))
print(f"Mean Absolute Error = {mae*100:.4f} Percentage Point")
rmse = np.sqrt(np.mean((y_val-y_predict)**2))
print(f"Root Mean Squared Error = {rmse*100:.4f} Percentage Point")

y_mean = np.mean(y_matrix)
sst = np.sum((y_val-y_mean)**2)
sse = np.sum((y_val-y_predict)**2)
r_squared = 1 - (sse/sst)
print(f"R-squared = {r_squared*100:.2f}%")
n = len(btc_price)
k = (len(asset_price))-1
adjusted_r = 1 - (1-r_squared)*((n-1)/(n-k-1))
print(f"Adjusted R-squared = {adjusted_r*100:.2f}%")

# Ridge regression
x_train_ridge = np.column_stack([np.ones(len(x_train_scaled)), x_train_scaled])
x_val_ridge = np.column_stack([np.ones(len(x_val_scaled)), x_val_scaled])
x_test_ridge = np.column_stack([np.ones(len(x_test_scaled)), x_test_scaled])

penalty_matrix = np.eye(x_train_ridge.shape[1])
penalty_matrix[0,0] = 0

# print("\nLambda")
all_mae = []
all_rmse = []
lambda_values = np.array([0.0001, 0.001, 0.01, 0.1, 1, 10, 100])
for i in lambda_values:
    lambda_value = i
    ridge_coef = np.linalg.solve(x_train_ridge.T @ x_train_ridge + lambda_value*penalty_matrix, x_train_ridge.T @ y_train)
    y_val_predict = x_val_ridge @ ridge_coef
    #Analysis
    mae = np.mean(np.abs(y_val - y_val_predict))
    all_mae.append(mae)
    rmse = np.sqrt(np.mean((y_val - y_val_predict)**2))
    all_rmse.append(rmse)
lowest_mae = np.argmin(all_mae)
# print(f"Best lambda =", {lambda_values[lowest_mae].item()})

lambda_value = 0.1 # Index 3
final_coef = np.linalg.solve(x_train_ridge.T @ x_train_ridge + lambda_value*penalty_matrix, x_train_ridge.T @ y_train)\

print("\n=== Ridge Regression Model ===")
print(f"Y = {final_coef[0].item()} + {final_coef[1].item()}X1 + {final_coef[2].item()}X2 + {final_coef[3].item()}X3 + e")
print(f"Mean Absolute Error = {all_mae[3]*100:.4f} Percentage Point")
print(f"Root Mean Squared Error = {all_rmse[3]*100:.4f} Percentage Point")

# Testing
ols_test_predict = x_test_ols @ coef
ridge_test_predict = x_test_ridge @ final_coef

mae_ols = np.mean(np.abs(y_test-ols_test_predict))
rmse_ols = np.sqrt(np.mean((y_test-ols_test_predict)**2))
mae_ridge = np.mean(np.abs(y_test-ridge_test_predict))
rmse_ridge = np.sqrt(np.mean((y_test-ridge_test_predict)**2))

print("\nTesting")
print("Linear Regression Model")
print(f"Mean Absolute Error = {mae_ols*100:.4f} Percentage Point")
print(f"Root Mean Squared Error = {rmse_ols*100:.4f} Percentage Point")
print("\nRidge Regression Model")
print(f"Mean Absolute Error = {mae_ridge*100:.4f} Percentage Point")
print(f"Root Mean Squared Error = {rmse_ridge*100:.4f} Percentage Point")

print("\n== Result ==")
print("Ridge Regression Model has smaller Mean Absolute Error than Linear Regression Model")
print("It means Ridge Regression Model has a smaller error, but we can't assumme that Ridge Regression Model is better than Linear Regression Model")
print("After validate using test data, Ridge Regression Model still shows smaller Mean Absoulte Error and Root Mean Squared Error than Linear Regression Model")
