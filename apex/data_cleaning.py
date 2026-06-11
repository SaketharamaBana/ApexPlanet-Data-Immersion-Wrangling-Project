import pandas as pd

# Load Dataset
df = pd.read_excel("ApexPlanet_DataAnalytics_Dataset.xlsx")

print("Before Cleaning")
print(df.isnull().sum())

# Convert Date Column
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# Fill Missing Age with Median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill Missing City with Unknown
df['City'] = df['City'].fillna('Unknown')

# Remove Duplicate Rows
df = df.drop_duplicates()

print("\nAfter Cleaning")
print(df.isnull().sum())

# ----------------------
# Feature Engineering
# ----------------------

# Age Group
df['Age_Group'] = pd.cut(
    df['Age'],
    bins=[0,18,30,45,60,100],
    labels=['Teen','Young Adult','Adult','Middle Age','Senior']
)

# Year
df['Year'] = df['Order_Date'].dt.year

# Month
df['Month'] = df['Order_Date'].dt.month_name()

# Sales Category
df['Sales_Level'] = pd.cut(
    df['Total_Sales'],
    bins=[0,50000,150000,300000,500000],
    labels=['Low','Medium','High','Very High']
)

# Save Clean Dataset
df.to_csv("Cleaned_Sales_Dataset.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final Shape:", df.shape)