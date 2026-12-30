import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

df = pd.read_csv('nhanes_matlab.csv')
col = 'Height'

# 1. Stratified split by binned Height (10 quantile bins)
df_strat = df.copy()
df_strat['Height_bin'] = pd.qcut(df_strat[col], q=10, labels=False, duplicates='drop')
df_strat['Height_bin'] = df_strat['Height_bin'].fillna(-1).astype(int)

train_strat, temp_strat = train_test_split(
    df_strat, train_size=0.6, stratify=df_strat['Height_bin'], random_state=42
)
test_strat, val_strat = train_test_split(
    temp_strat, test_size=0.5, stratify=temp_strat['Height_bin'], random_state=42
)

# 2. Random shuffle split (using seed=64 from a quick search)
train_rand, temp_rand = train_test_split(df, train_size=0.6, random_state=64, shuffle=True)
test_rand, val_rand = train_test_split(temp_rand, test_size=0.5, random_state=64, shuffle=True)

# 3. Round-robin / Modulo interleaving (0,1,2 -> train; 3 -> test; 4 -> validate)
idx = np.arange(len(df)) % 5
train_mod = df[np.isin(idx, [0, 1, 2])]
test_mod = df[idx == 3]
val_mod = df[idx == 4]

# Compare results
for name, tr, te, va in [
    ("Stratified (deciles)", train_strat, test_strat, val_strat),
    ("Random (seed=64)", train_rand, test_rand, val_rand),
    ("Modulo (mod 5)", train_mod, test_mod, val_mod),
]:
    diff = abs(tr[col].mean() - va[col].mean())
    print(f"{name:22s} | diff={diff:.6f} cm | test_std={te[col].std():.4f} cm")
