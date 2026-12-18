import numpy as np

# Step 1: Create random 1D array (120 values)

np.random.seed(42)

data = np.random.randint(100, 1000, 120).astype(float)

print("1D Array:")
print(data)


# Step 2: Reshape into 30 x 4 matrix

matrix = data.reshape(30, 4)

print("\n30 Days x 4 Cities Matrix:")
print(matrix)


# Step 3: Reshape into weekly view (3 x 10 x 4)

weekly_view = matrix.reshape(3, 10, 4)

print("\nWeekly View:")
print(weekly_view)


# Step 4: Row-wise statistics (daily)

print("\nDaily Statistics:")

daily_sum = np.sum(matrix, axis=1)
daily_mean = np.mean(matrix, axis=1)
daily_std = np.std(matrix, axis=1)
daily_max = np.argmax(matrix, axis=1)

print("Daily Sum:", daily_sum)
print("Daily Mean:", daily_mean)
print("Daily Standard Deviation:", daily_std)
print("City with Maximum Value (index):", daily_max)


# Step 5: Column-wise statistics (city-wise)

print("\nCity-wise Statistics:")

city_sum = np.sum(matrix, axis=0)
city_mean = np.mean(matrix, axis=0)
city_std = np.std(matrix, axis=0)
city_max = np.argmax(matrix, axis=0)

print("City Total:", city_sum)
print("City Average:", city_mean)
print("City Standard Deviation:", city_std)
print("Day with Maximum Value:", city_max)


# Step 6: Extract specific week and city slices

print("\nSlicing Operations:")

first_week = weekly_view[0]

print("First Week Data:")
print(first_week)

first_city = matrix[:, 0]

print("\nFirst City Data:")
print(first_city)

first_10_days = matrix[:10, :]

print("\nFirst 10 Days:")
print(first_10_days)


# Step 7: Boolean indexing (90th percentile outliers)

percentile_90 = np.percentile(matrix, 90)

outliers = matrix[matrix > percentile_90]

print("\n90th Percentile:", percentile_90)
print("Outlier Values:")
print(outliers)


# Step 8: Broadcasting - percentage share

daily_total = np.sum(matrix, axis=1, keepdims=True)

percentage_share = (matrix / daily_total) * 100

print("\nPercentage Share:")
print(percentage_share)


# Step 9: Apply 10% tax using broadcasting

tax_rate = 0.10

taxed_values = matrix * (1 + tax_rate)

print("\nValues After 10% Tax:")
print(taxed_values)


# Step 10: Insert invalid values (NaN)

matrix[0, 0] = np.nan
matrix[5, 2] = np.nan
matrix[10, 1] = np.nan

print("\nMatrix With Invalid Values:")
print(matrix)


# Step 11: Replace NaN with column-wise median

for col in range(matrix.shape[1]):

    median_value = np.nanmedian(matrix[:, col])

    mask = np.isnan(matrix[:, col])

    matrix[mask, col] = median_value

print("\nMatrix After Replacing NaN:")
print(matrix)


# Step 12: Final Summary

print("\n========== FINAL SUMMARY ==========")

print("Total Days:", matrix.shape[0])
print("Total Cities:", matrix.shape[1])

print("Overall Mean:", np.mean(matrix))
print("Overall Maximum:", np.max(matrix))
print("Overall Minimum:", np.min(matrix))

print("\nAnalysis Completed Successfully!")