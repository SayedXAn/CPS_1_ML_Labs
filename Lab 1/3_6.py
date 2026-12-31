import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('nhanes_matlab.csv')
n_total = len(df)

# Split into train (60%), test (20%), validate (20%)
train_end = int(0.6 * n_total)
test_end = int(0.8 * n_total)

train = df.iloc[:train_end]
test = df.iloc[train_end:test_end]
validate = df.iloc[test_end:]

# Compute statistics using 'Height'
col = 'Height'
train_mean = train[col].mean()
validate_mean = validate[col].mean()
test_std = test[col].std()
mean_diff = abs(train_mean - validate_mean)

print(f"train mean: {train_mean:.4f}")
print(f"validate mean: {validate_mean:.4f}")
print(f"|train_mean - validate_mean|: {mean_diff:.4f}")
print(f"test std: {test_std:.4f}")
print(f"Is difference < test std? {mean_diff < test_std}")

# Plot histograms
fig, axs = plt.subplots(1, 3, figsize=(15, 4.5))

axs[0].hist(train[col].dropna(), bins=20, color='steelblue', edgecolor='black')
axs[0].set_title(f'Train Set ({len(train)} rows, 60%)')
axs[0].set_xlabel('Height (cm)')
axs[0].set_ylabel('Frequency')
axs[0].axvline(train_mean, color='red', linestyle='--', linewidth=1.5, label=f'Mean: {train_mean:.2f}')
axs[0].legend()

axs[1].hist(test[col].dropna(), bins=20, color='darkorange', edgecolor='black')
axs[1].set_title(f'Test Set ({len(test)} rows, 20%)')
axs[1].set_xlabel('Height (cm)')
axs[1].set_ylabel('Frequency')
axs[1].axvline(test[col].mean(), color='red', linestyle='--', linewidth=1.5, label=f'Mean: {test[col].mean():.2f}')
axs[1].legend()

axs[2].hist(validate[col].dropna(), bins=20, color='seagreen', edgecolor='black')
axs[2].set_title(f'Validate Set ({len(validate)} rows, 20%)')
axs[2].set_xlabel('Height (cm)')
axs[2].set_ylabel('Frequency')
axs[2].axvline(validate_mean, color='red', linestyle='--', linewidth=1.5, label=f'Mean: {validate_mean:.2f}')
axs[2].legend()

plt.suptitle('Height Distribution Across Train, Test, and Validate Splits', fontsize=14)
plt.tight_layout()
plt.show()
