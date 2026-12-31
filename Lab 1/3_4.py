import pandas as pd

# Read data
data = pd.read_csv('nhanes_matlab.csv')
data_Height = data['Height'].dropna()

x_min = data_Height.min()
x_max = data_Height.max()

# 1. Min-Max Scaling to [0, 1] (like MATLAB's rescale(data_Height))
data_Height_scaled = (data_Height - x_min) / (x_max - x_min)

# 2. Scale to a custom interval [0, 10] (like MATLAB's rescale(data_Height, 0, 10))
lower = 0
upper = 10
R = lower + ((data_Height - x_min) / (x_max - x_min)) * (upper - lower)

print(f"Original Height -> min: {x_min:.2f}, max: {x_max:.2f}, mean: {data_Height.mean():.2f}")
print(f"Scaled [0, 1]   -> min: {data_Height_scaled.min():.2f}, max: {data_Height_scaled.max():.2f}, mean: {data_Height_scaled.mean():.4f}")
print(f"Scaled [0, 10]  -> min: {R.min():.2f}, max: {R.max():.2f}, mean: {R.mean():.4f}")
