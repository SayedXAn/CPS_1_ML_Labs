import pandas as pd
import matplotlib.pyplot as plt

# Read data
data = pd.read_csv('nhanes_matlab.csv')
data_Height = data['Height'].dropna()

# Min-Max scaling to [0, 1]
x_min = data_Height.min()
x_max = data_Height.max()
data_Height_scaled = (data_Height - x_min) / (x_max - x_min)

# Create 1x2 subplots
fig, axs = plt.subplots(1, 2, figsize=(12, 4.5))

# Before scaling
axs[0].hist(data_Height, bins=20, color='steelblue', edgecolor='black')
axs[0].set_title('Height Histogram (Before Scaling)')
axs[0].set_xlabel('Height (cm)')
axs[0].set_ylabel('Frequency')

# After scaling
axs[1].hist(data_Height_scaled, bins=20, color='seagreen', edgecolor='black')
axs[1].set_title('Height Histogram (After Min-Max Scaling)')
axs[1].set_xlabel('Scaled Height [0, 1]')
axs[1].set_ylabel('Frequency')

plt.tight_layout()
plt.show()
