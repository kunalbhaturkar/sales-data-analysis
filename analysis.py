import pandas as pd
import matplotlib.pyplot as plt

file = pd.read_csv('sales_data.csv')

print("\nSales Dataset:\n")
print(file)

print("\nTotal Sales:")
print(file['Sales'].sum())

print("\nTotal Profit:")
print(file['Profit'].sum())

category_sales = file.groupby('Category')['Sales'].sum()

print("\nCategory Wise Sales:\n")
print(category_sales)

category_sales.plot(kind='bar')

plt.title('Category Wise Sales')
plt.xlabel('Category')
plt.ylabel('Sales')

plt.show()