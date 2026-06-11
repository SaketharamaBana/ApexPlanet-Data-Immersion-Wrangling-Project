import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Cleaned_Sales_Dataset.csv")

# Sales by Category
df.groupby('Category')['Total_Sales'].sum().plot(kind='bar')
plt.title("Sales by Category")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# Sales by City
df.groupby('City')['Total_Sales'].sum().sort_values(ascending=False).head(10).plot(kind='bar')
plt.title("Top 10 Cities by Sales")
plt.tight_layout()
plt.savefig("sales_by_city.png")
plt.show()