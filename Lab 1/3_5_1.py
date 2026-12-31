import pandas as pd
from sklearn.impute import KNNImputer

data = pd.read_csv('nhanes_matlab.csv')
height = data['Height'].copy()

# 1. Mean of all values
mean_all = height.mean()
height_mean = height.fillna(mean_all)

# 2. Median of the first 20 values
median_20 = height.iloc[:20].median()
height_median20 = height.fillna(median_20)

# 3. Minimum of the normalized data (Min-Max scaled to [0, 1])
height_norm = (height - height.min()) / (height.max() - height.min())
min_norm = height_norm.min() # 0.0
height_norm_min = height_norm.fillna(min_norm)

# 4. Alternative method: KNN Imputation (k=5 nearest neighbors)
features = ['Height', 'Weight', 'Age', 'BMI']
knn_imputer = KNNImputer(n_neighbors=5)
imputed_arr = knn_imputer.fit_transform(data[features])
height_knn = pd.Series(imputed_arr[:, 0], index=data.index)

print(f"Mean of all values:        {mean_all:.4f} cm (NaNs left: {height_mean.isna().sum()})")
print(f"Median of first 20 values: {median_20:.4f} cm (NaNs left: {height_median20.isna().sum()})")
print(f"Min of normalized data:    {min_norm:.4f} (NaNs left: {height_norm_min.isna().sum()})")
print(f"KNN Imputation (k=5):      NaNs left: {height_knn.isna().sum()}")
