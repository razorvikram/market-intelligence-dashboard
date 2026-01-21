import pandas as pd

# Step 1: Load Excel file
file_path = r"C:\Users\vikra\Desktop\Capstone 1\CryptoData.xlsx"
df = pd.read_excel(file_path)

# Step 2: Detect actual column names (case-insensitive search)
date_col = next((col for col in df.columns if 'date' in col.lower()), None)
vol_col = next((col for col in df.columns if 'volume' in col.lower()), None)

if not date_col or not vol_col:
    raise ValueError("Date/Time or Volume column not found.")

# Step 3: Clean and drop nulls
df = df[[date_col, vol_col]].dropna()

# Step 4: IQR method for outlier detection
Q1 = df[vol_col].quantile(0.25)
Q3 = df[vol_col].quantile(0.99)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Step 5: Filter outliers
outliers = df[(df[vol_col] < lower_bound) | (df[vol_col] > upper_bound)]

# Step 6: Output
print(f"Total Outliers Detected: {len(outliers)}")
print(outliers.head())

# Optional: Save to Excel or CSV
# outliers.to_excel("Volume_Outliers.xlsx", index=False)
# outliers.to_csv("Volume_Outliers.csv", index=False)
