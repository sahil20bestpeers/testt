# Using Pandas + Numpy, do the following:
# Load the data into Pandas DataFrames.
# Load the data into Pandas DataFrames.
import numpy as np
import pandas as pd


sales_data = pd.to_dataframe(sales.csv, columns =['sale_id', 'store_id', 'product_id', 'quantity', 'sale_date', 'revenue'
])


# Clean the data → handle missing values .

data.isnull().sum()
data['revenue'].mean() = mean_value 
data['revenue'] = data['revenue'].fillna(mean_value)
data = data['revenue']
# Filter only sales in Germany during July 2023.

filtered_df = data.filter(where Location = 'Germany' and sales_date = 'july 2023')

# Merge with weather data (on store_id and date).

merged_data = pd.merge(sales_data,weather_data , on = store_id, how = 'inner')

# Compute total revenue per product category (assume mapping is given as a Python dict).

total_revenue = data.groupby('product')['revenue'].sum()


# Find the top 3 categories by revenue.

top_categories = data.groupby('categories')['revenue'].sum()
top_categories 

# Calculate the average daily temperature during those sales days.


avg_daily_temperature = data.rolling_avergae(on = 1)



# Write a function that takes country + month as input and returns the top 3 categories + average temperature. -->

def country_
