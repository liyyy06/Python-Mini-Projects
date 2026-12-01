import numpy as np

print("=====Risk Dashboard and Outlier Detector=====")

return_asset = np.array([1.5, -0.7, 0.9, 0.5, -0.1]) # Making list of asset's return
n = len(return_asset) # Making variable of total of return (days)

mean_ret = return_asset.mean() # Calculating asset's return mean
print("Rata-rata return asset: ", mean_ret)

std_ret = return_asset.std(ddof=1) # Calculating standard deviation
var_ret = std_ret**2 # Calculating variance
print("Variance: ", var_ret) # Variance = How far return spread from return mean (S²), using all data
print("Standard deviation: ", std_ret) # Standard devation (S)

print("Z-score: ") 
z_score = (return_asset-mean_ret)/std_ret # Calculating z-score
for i in range(len(return_asset)): # Z-score = checking 1 observation position to do outlier check later
    print(f"Asset {i+1}: {z_score[i]}")

outliers = np.abs(z_score) > 2 # Finding outlier
outliers_assets = [] # Making empty list to add outlier later

for i in range(len(outliers)):
    if outliers[i]:
        outliers_assets.append(f"Asset {i+1} ({return_asset[i]}%)") # Adding outlier to the empty list

print("Outliers return: ", outliers_assets) # Showing outlier
