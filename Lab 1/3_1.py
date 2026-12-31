import pandas as pd
wholeDataSheet = pd.read_excel('nhanes_matlab.xlsx')
chunksize = 50
chunkData = pd.read_csv("nhanes_matlab.csv", chunksize=chunksize)
data_50 = next(chunkData)
print(data_50)
data_100 = next(chunkData)
print(data_100)
data_150 = next(chunkData)
print(data_150)

#Read unstructured data
filename = 'processed_data.txt'
file_data = open(filename, 'r')
oneLine = file_data.readline()
print(oneLine) #single line read
print(file_data.readlines()) #multiple lines read

#Read structured data with format
import csv
file_data.seek(0) # rewind file
myData = list(csv.reader(file_data, delimiter=' '))
file_data.close()


write_data = data_50.iloc[0:6, 0:5] # 0:6 -> 0 is the start index, 6 is the count
# Write to a new Excel file
filename = 'new_data.xlsx'
write_data.to_excel(filename, index=False)


importantFields = ['id', 'Height', 'Weight']
# Extract the required columns by name
data_useful = data_50[importantFields]
print(data_useful)
# Alternative: extract the required columns by index (first 3 columns)
data_useful1= data_50.iloc[:, 0:3]
print(data_useful1)



import numpy as np
# --- Minimum and Maximum values ---
# Extract only the 'Height' column
data_Height = data_useful['Height']
# Minimum and maximum values for Height
min_Height = data_Height.min()
max_Height = data_Height.max()
print("Minimum Height:", min_Height)
print("Maximum Height:", max_Height)
# --- ID of the minimum Height ---
# Select ID and Height columns
data_ID_Height = data_useful[['id', 'Height']]
print(data_ID_Height)
# Convert to NumPy array (similar to MATLAB table2array)
data_ID_Height_arr = data_ID_Height.to_numpy()
print(data_ID_Height_arr)
# Find index of the minimum Height
idx_min = np.nanargmin(data_ID_Height_arr[:, 1])
print(idx_min)
# Extract the minimum Height and corresponding ID
min_Height_value = data_ID_Height_arr[idx_min, 1]
id_min_Height = data_ID_Height_arr[idx_min, 0]
print("Minimum Height value:", min_Height_value)
print("ID of minimum Height:", int(id_min_Height))
# Find index of the maximum Height
idx_max = np.nanargmax(data_ID_Height_arr[:, 1])
print(idx_max)
# Extract the maximum Height and corresponding ID
max_Height_value = data_ID_Height_arr[idx_max, 1]
id_max_Height = data_ID_Height_arr[idx_max, 0]
print("Maximum Height value:", max_Height_value)
print("ID of maximum Height:", int(id_max_Height))


from scipy import stats
mean_Height1 = data_Height.mean()
median_Height1 = data_Height.median()
mode_Height1 = stats.mode(data_Height, keepdims= True)[0][0] # mode() returns an array; it also returns NaN when the column contains missing values
stddev_Height1 = data_Height.std()
# ALTERNATIVE, USING NUMPY:
import numpy as np
mean_Height1 = np.mean(data_Height)
median_Height1 = np.median(data_Height)
mode_Height1 = stats.mode(data_Height, keepdims=True)[0][0]
stddev_Height1 = np.std(data_Height, ddof=1)


mean_Height2 = np.nanmean(data_ID_Height_arr)
median_Height2 = np.nanmedian(data_ID_Height_arr)
stddev_Height2 = np.nanstd(data_ID_Height_arr, ddof=1) # ddof=1 for sample std (like MATLAB)


import matplotlib.pyplot as plt
# Read data
data = pd.read_excel('nhanes_matlab.xlsx')
data_ID_Height = data[['id', 'Height']]
data_ID_Height_arr = data_ID_Height.to_numpy()
# --- Plot first 40 heights as a line ---
plt.figure()
plt.plot(data_ID_Height_arr[0:40, 1])
plt.title('First 40 Heights')
plt.xlabel('Index')
plt.ylabel('Height')
plt.show()
# --- Plot multiple lines ---
space = np.arange(1, 41)
l1 = data_ID_Height_arr[0:40, 1]
l2 = data_ID_Height_arr[40:80, 1]
plt.figure()
plt.plot(space, l1, space, l2)
plt.title('Multiple Lines')
plt.xlabel('Index')
plt.ylabel('Height')
plt.show()
# --- Line styles, colors, and markers ---
plt.figure()
plt.plot(space, l1, '--', label='Dashed line')
plt.plot(space, l2, ':', label='Dotted line')
plt.legend()
plt.title('Different Line Styles')
plt.show()
# More line specification examples (color + marker + style)
plt.figure()
plt.plot(space, l1, 'g', label='Green line')
# 'g' green solid line
plt.plot(space, l2, 'c*', label='Cyan star markers') # 'c*' cyan stars
plt.legend()
plt.title('Color and Marker Styles')
plt.show()

# --- Subplots (2x2 grid) ---
l3 = data_ID_Height_arr[80:120, 1]
l4 = data_ID_Height_arr[120:160, 1]
fig, axs = plt.subplots(2, 2)
axs[0, 0].plot(space, l1)
axs[0, 0].set_title('Plot 1')
axs[0, 1].plot(space, l2)
axs[0, 1].set_title('Plot 2')
axs[1, 0].plot(space, l3)
axs[1, 0].set_title('Plot 3')
axs[1, 1].plot(space, l4)
axs[1, 1].set_title('Plot 4')
plt.tight_layout()
plt.show()
# --- Handles: modify line appearance after plotting ---
fig, ax = plt.subplots()
p, = ax.plot(space, l1) # note the comma: returns a Line2D object
p.set_marker('*') # add asterisk markers
p.set_color('black') # change line color to black
ax.set_title('Customized Line Appearance')
plt.show()



import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
# Read data
data = pd.read_excel('nhanes_matlab.xlsx')
# --- Create a heatmap ---
# A heatmap needs two CATEGORICAL variables (the two axes) and one
# NUMERICAL variable (the colour), aggregated per cell:
# - rows correspond to 'Race'
# - columns correspond to 'Gender'
# - colour is the mean 'Height' of everyone in that group
# Use pivot_table, not pivot: pivot fails when a group has more than
# one row, and this dataset has several visits per participant.
pivot_table = data.pivot_table(index='Race', columns='Gender', values='Height', aggfunc='mean')
# Create heatmap
plt.figure(figsize=(5, 4))
sns.heatmap(pivot_table, annot=True, fmt='.1f', cmap='viridis')
# annot=True prints the value in each cell, fmt ='.1f' rounds it to 1 decimal
# you can change the colormap, e.g. 'coolwarm', 'plasma'
plt.title('Mean Height by Race and Gender')
plt.xlabel('Gender')
plt.ylabel('Race')
plt.show()


import pandas as pd
import matplotlib.pyplot as plt
# Read data
data = pd.read_excel('nhanes_matlab.xlsx')
data_ID_Height = data[['id', 'Height']]
data_ID_Height_arr = data_ID_Height.to_numpy()
plt.figure()
plt.hist(data_ID_Height_arr[0:2000, 1])
plt.title('Histogram of Heights (first 2000 samples)')
plt.xlabel('Height')
plt.ylabel('Frequency')
plt.show()
# --- Histogram with exactly 10 bins ---
plt.figure()
plt.hist(data_ID_Height_arr[0:2000, 1], bins=10)
plt.title('Histogram of Heights (10 bins)')
plt.xlabel('Height')
plt.ylabel('Frequency')
plt.show()
# --- Histogram with custom bin edges ---
plt.figure()
plt.hist(data_ID_Height_arr[0:2000, 1], bins =[100, 130, 160, 190])
plt.title('Histogram of Heights (custom bin edges)')
plt.xlabel('Height')
plt.ylabel('Frequency')
plt.show()