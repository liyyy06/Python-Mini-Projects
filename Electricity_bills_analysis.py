import numpy as np

print("=== Which household characteristics explain monthly electricity expenses? ===")
print("This model will use 3 independent variables. Such as, house size, occupants and air conditioner usage")

# 20 Electricity bills data (USD)
electricity_bill = np.array([
    85, 110, 125, 95, 145,
    155, 120, 180, 165, 105,
    195, 135, 210, 175, 90,
    185, 150, 115, 225, 160
])

# 20 House size data (m^2)
house_size = np.array([
    60, 75, 80, 65, 95,
    100, 85, 120, 110, 70,
    130, 90, 140, 115, 55,
    125, 95, 75, 150, 105
])

# 20 Occupants data
occupants = np.array([
    2, 3, 4, 2, 4,
    5, 3, 5, 4, 2,
    6, 3, 6, 5, 2,
    5, 4, 3, 7, 4
])

# 20 AC usage data (hours/day)
ac_usage = np.array([
    3, 4, 5, 4, 6,
    6, 5, 8, 7, 5,
    8, 6, 9, 7, 3,
    8, 6, 4, 10, 7
])

# Y matrix (Dependent variable) -> Electricity bill
y_matrix = np.column_stack([electricity_bill]) # [20,1]
# print(y_matrix.shape) # Checking Y matrix shape

# X matrix (Independent variables) -> house size, occupants, ac usage
x_matrix = np.column_stack([np.ones(len(y_matrix)), house_size, occupants, ac_usage]) # [20, 4]
# print(x_matrix.shape) # Checking X matrix shape

# Calculating sensitivity
coef = np.linalg.lstsq(x_matrix, y_matrix, rcond=None)[0] # [4,1]
# print(coef.shape) # Checking coefficient matrix shape
# print("\nEstimated Sensitivity")
# print(f"House size = {coef[1].item()}")
# print(f"Occupants = {coef[2].item()}")
# print(f"Air Conditioner usage = {coef[3].item()}")

print(f"\n== Multi-Linear Regression Model ==")
print("Assume electricity bill as Y, house size as X1, occupants as X2, ac usage as X3")
print(f"Y = {coef[0].item()} + {coef[1].item()}X1 + {coef[2].item()}X2 + {coef[3].item()}X3 + Error")

# Predict
predict = x_matrix@coef # [20,1]
# print(predict.shape) # Checking predict matrix shape

# Residual Analysis (MAE, MSE, SSE, SST, SSR)
print("\n== Model Residual Analysis ==")
mae = np.mean(np.abs(y_matrix-predict))
mse = np.mean((y_matrix-predict)**2)
rmse = np.sqrt(mse)
print(f"Mean Absolute Error Model = {mae:.3f}USD")
print(f"Root Mean Squared Error Model = {rmse:.3f}USD")

# Explained and unexplained variation from model
print("\n== Explained and Unexplained Variation ==")
y_mean = np.mean(electricity_bill)
sst = np.sum((y_matrix-y_mean)**2)
sse = np.sum((y_matrix-predict)**2)
r_squared = 1 - (sse/sst)
print(f"Explained Variation = {r_squared*100:.4f}%")
print(f"Unexplained Variation = {(sse/sst)*100:.4f}%")

n = len(y_matrix) # Total data
k = 3 # Independent variables
adjusted_r = 1 - (1-r_squared)*((n-1)/(n-k-1))
print(f"Adjusted R-squared: {adjusted_r:.4f}")

# Correlation Matrix
print("\nVariables Correlation Check")
x_new_matrix = np.column_stack([house_size, occupants, ac_usage])
x_matrix_cor = np.corrcoef(x_new_matrix, rowvar=False)
variables = np.array(["House size", "Occupants", "AC usage"])

for i in range(len(variables)):
    for j in range(1+i, len(variables)):
        correlation = x_matrix_cor[i,j] # Variables correlation matrix
        print(f"{variables[i]} VS {variables[j]}: {correlation:.4f}")
print("-> All variables show strong correlation")


# Variance Inflation Factor
print("\n== Variance Inflation Factor ==")

# House size benchmark
occ_ac_matrix = np.column_stack([np.ones(len(y_matrix)), occupants, ac_usage])
house_size_matrix = np.column_stack([house_size])
occ_ac = np.linalg.lstsq(occ_ac_matrix, house_size_matrix, rcond=None)[0]
print("Benchmark = House size")
# print("Estimated beta")
# print(f"Occupants = {occ_ac[1].item()}")
# print(f"AC usage = {occ_ac[2].item()}")
print("House size as Y, occupants as X1, ac usage as X2")
print(f"Regression Model -> Y = {occ_ac[0].item()} + {occ_ac[1].item()}X1 + {occ_ac[2].item()}X2 + error")
# Model analysis
house_size_predict = occ_ac_matrix @ occ_ac
house_size_mean = np.mean(house_size)
sst = np.sum((house_size_matrix-house_size_mean)**2)
sse = np.sum((house_size_matrix-house_size_predict)**2)
r_house_size = 1 - (sse/sst)
vif_housesize = 1/(1 - r_house_size)
print(f"VIF = {vif_housesize:.3f}")

# Occupants benchmark
house_ac_matrix = np.column_stack([np.ones(len(y_matrix)), house_size, ac_usage])
occ_matrix = np.column_stack([occupants])
house_ac = np.linalg.lstsq(house_ac_matrix, occ_matrix, rcond=None)[0]
print("\nBenchmark = Occupants")
# print("Estimated beta")
# print(f"House size = {house_ac[1]}")
# print(f"AC usage = {house_ac[2]}")
print("Assume occupants as Y, house size as X1, ac usage as X2")
print(f"Regression Model -> Y = {house_ac[0].item()} + {house_ac[1].item()}X1 + {house_ac[2].item()} + error")
# Model analysis
occ_predict = house_ac_matrix @ house_ac
occ_mean = np.mean(occupants)
sst = np.sum((occ_matrix - occ_mean)**2)
sse = np.sum((occ_matrix - occ_predict)**2)
r_occ = 1 - (sse/sst)
vif_occ = 1 / (1 - r_occ)
print(f"VIF = {vif_occ:.3f}")

# AC usage 
house_occ_matrix = np.column_stack([np.ones(len(y_matrix)), house_size, occupants])
ac_matrix = np.column_stack([ac_usage])
house_occ = np.linalg.lstsq(house_occ_matrix, ac_matrix, rcond=None)[0]
print("\nAC usage benchmark")
print("Assume AC usage as Y, house size as X1, occupants as X2")
print(f"Regression Model -> Y = {house_occ[0].item()} + {house_occ[1].item()}X1 + {house_occ[2].item()}X2 + error")
# Model analysis
ac_predict = house_occ_matrix @ house_occ
ac_mean = np.mean(ac_usage)
sst = np.sum((ac_matrix - ac_mean)**2)
sse = np.sum((ac_matrix - ac_predict)**2)
r_ac = 1 - (sse/sst)
vif_ac = 1 / (1-r_ac)
print(f"VIF = {vif_ac:.3f}")

print("\n=== RESULT ===")
print(""""The multiple linear regression model examines the relationship between monthly electricity expenses and three household characteristics: house size, number of occupants, and air conditioner usage.
The model achieves an R-squared of 99.48%, indicating that approximately 99.48% of the variation in electricity expenses in this dataset is explained by the three independent variables. 
The model also produces a MAE of $2.36 and RMSE of $2.87.
All three regression coefficients are positive, suggesting that larger house sizes, more occupants, and greater air conditioner usage are associated with higher electricity expenses, holding the other variables constant.
However, the correlation matrix and VIF analysis reveal substantial multicollinearity among the independent variables. House size has the highest VIF (68.9979), followed by AC usage (37.9406) and occupants (13.8647). 
This indicates that the individual contribution of each predictor may be difficult to estimate reliably.
Therefore, although the model demonstrates a strong fit to the training dataset, further diagnostic analysis is necessary before drawing stronger conclusions.""")

# Ridge regression
y = y_matrix
x = x_matrix
# Data split
x_train = x[:9]
x_val = x[9:14]
x_test = x[14:20]
y_train = x[:9]
y_val = x[9:14]
y_test = x[14:20]

x_mean = np.mean(x_train[:, 1:], axis=0)
x_std = np.std(x_train[:, 1:], axis=0, ddof=0)

x_train_scaled = (x_train[:,1:]-x_mean)/x_std
x_val_sclaled = (x_val[:,1:]-x_mean)/x_std
x_test_scaled = (x_test[:,1:]-x_mean)/x_std

x_train = np.column_stack([np.ones(len(x_train)), x_train_scaled])
x_val = np.column_stack([np.ones(len(x_val)), x_val_sclaled])
x_test = np.column_stack([np.ones(len(x_test)), x_test_scaled])
