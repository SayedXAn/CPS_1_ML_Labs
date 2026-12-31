import pandas as pd
import numpy as np

chunksize = 500
chunkData = pd.read_csv("nhanes_matlab.csv", chunksize=chunksize)
data_500 = next(chunkData)

heights = data_500['Height'].dropna().to_numpy()

N = len(heights)
mu = np.sum(heights) / N
sigma = np.sqrt(np.sum((heights - mu) ** 2) / N)

print("Standard deviation:", sigma)
