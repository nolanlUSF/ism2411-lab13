# A boolean filter checks whether rows meet a certain condition and returns only where the condition is true. For example, Look through all 5000 orders and keep only the orders above $1000.
# The difference between [] and [[]] is that [] returns one column as a series, whereas [[]] returns one column as a dataframe. This matters when deciding if you want multiple oclumns or keep the data in DataFrame format.
# Pandas can handle large datasets and repeat operations quickly. It can filter through thousands of sales records in seconds.



# Exercise 1
import pandas as pd
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print("\nShape:")
print(df.shape)
print("\nColumns:")
print(df.columns.tolist())
print("\nData Types:")
print(df.dtypes)

# Exercise 2
south = df[df['region'] == 'South']
print("\nSouth Region Order Count:")
print(len(south))
print("\nSouth Region Preview:")
print(south.head())

# Exercise 3
print("\nTop 5 Orders by Revenue:")
print(df.sort_values('revenue', ascending=False).head(5))

# Exercise 4
big_south = df[(df['region']== 'South') & (df['revenue'] > 1000)]
print("\nBig South Orders Count:")
print(len(big_south))
print("\nBig South Orders Preview:")
print(big_south.head(5))

# Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']
print("\nUpdated DataFrame:")
print(df.head())
print("\nMean per-unit price:")
print(df['per_unit'].mean())

# Exercise 6
print("\nUnique Regions:")
print(df['region'].unique())
print("\nRegion Counts:")
print(df['region'].value_counts())

# Exercise 7
sales_subset = df[['region', 'product','revenue']]

print("\nSales Subset Shape:")
print(sales_subset.shape)
print("\nSales Subset Preview:")
print(sales_subset.head())

# Exercise 8
df.to_csv('data/explored.csv', index=False)
