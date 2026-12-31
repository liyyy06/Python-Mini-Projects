import numpy as np

print("===== STATIC ALPHA & BETA VS ROLLING ALPHA & BETA =====")
print("Which one is better?")
# BTC price (USD) - Target
btc_price = np.array([
    42000, 43500, 42800, 45100, 46800, 45500,
    48200, 49700, 48900, 51500, 50300, 52800,
    54500, 53200, 56100, 57800, 56500, 59200,
    61000, 59800, 62500, 64100, 62800, 65500,
    67200, 66000, 68800, 70500, 69300, 72100,
    73900, 72600, 75400, 77100, 75900, 78800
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

asset = np.array([btc_price, spy_price])
simple_return = (asset[:, 1:]-asset[:, :-1])/asset[:, :-1]

# Static beta calculation
btc_spy_covariance = np.cov(simple_return[0], simple_return[1], ddof=1)[0,1]
variance = np.var(simple_return[1], ddof=1)
r_spy = np.array(simple_return[1])
r_btc = np.array(simple_return[0])
x_matrix = np.column_stack([np.ones(len(r_spy)), r_spy])
y_matrix = np.column_stack(r_btc)

static_beta = btc_spy_covariance/variance # Static beta
print(f"\nStatic beta = {static_beta}") # 
print(f"Every 1 percentage point change in SPY, using average historical sensitivity of BTC tends to move on average by {static_beta:.4f} percentage point")
btc_mean = np.mean(r_btc)
spy_mean = np.mean(r_spy)
static_alpha = btc_mean - (static_beta*spy_mean) # Static alpha
print(f"Static alpha = {static_alpha}")
y_predict = static_alpha + (static_beta*r_spy)
mae = np.mean(np.abs(y_matrix - y_predict))
rmse = np.sqrt(np.mean((y_matrix - y_predict)**2))
print(f"Mean Absolute Error = {mae}")
print(f"Root Mean Squared Error = {rmse}")

# Rolling beta calculation
print("\nRolling alpha and beta are not shown")
w = 5
errors = []
for t in range(w, len(r_spy)):
    x = r_spy[t-w:t]
    y = r_btc[t-w:t]
    dx = x - x.mean()
    dy = y - y.mean()
    beta = np.sum(dx*dy)/np.sum(dx**2)
    # Per period using 5 data
    rolling_alpha = y.mean() - (beta*x.mean())
    errors.append(r_btc[t] - (rolling_alpha + beta * r_spy[t]))

errors = np.array(errors)
static_errors = r_btc[w:] - y_predict[w:]

mae = np.mean(np.abs(static_errors))
rmse = np.sqrt(np.mean((static_errors)**2))

print(f"Mean Absolute Error = {mae}")
print(f"Root Mean Squared Error = {rmse}")
