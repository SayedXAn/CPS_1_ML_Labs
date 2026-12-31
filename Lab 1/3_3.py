import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv('nhanes_matlab.csv')
data_clean = data.dropna(subset=['Diabetes', 'BMI'])

fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

# 1. Diabetes vs Gender (color = mean BMI)
pivot_gender = data_clean.pivot_table(
    index='Diabetes', columns='Gender', values='BMI', aggfunc='mean'
)
sns.heatmap(
    pivot_gender, annot=True, fmt='.1f', cmap='viridis', ax=axes[0],
    cbar_kws={'label': 'Mean BMI'}
)
axes[0].set_title('Mean BMI by Diabetes Status & Gender')
axes[0].set_xlabel('Gender')
axes[0].set_ylabel('Diabetes')

# 2. Race vs Diabetes (color = mean BMI)
pivot_race = data_clean.pivot_table(
    index='Race', columns='Diabetes', values='BMI', aggfunc='mean'
)
sns.heatmap(
    pivot_race, annot=True, fmt='.1f', cmap='viridis', ax=axes[1],
    cbar_kws={'label': 'Mean BMI'}
)
axes[1].set_title('Mean BMI by Race & Diabetes Status')
axes[1].set_xlabel('Diabetes')
axes[1].set_ylabel('Race')

plt.tight_layout()
plt.show()
