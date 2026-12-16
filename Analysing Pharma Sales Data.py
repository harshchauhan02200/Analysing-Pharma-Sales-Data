import pandas as pd
import matplotlib.pyplot as plt

print("------------RAW DATA----------------")

df = pd.read_csv("salesdaily.csv")
print(df.head())

print("-----------OUTPUT-------------------")

# ------->> check basic data <<---------

print(df.isnull().sum())
print(df.dtypes)

#  -------->> Duplicated values checked <<----------

print("duplicated values = " , df.duplicated().sum())

# Convert date column

df["datum"] = pd.to_datetime(df["datum"])
df = df.sort_values("datum")
print(df.info())

#  -------->> List Created <<--------

drug_columns = [
    "M01AB",
    "M01AE",
    "N02BA",
    "N02BE",
    "N05B",
    "N05C",
    "R03",
    "R06"
]

#  to check wheather any text is pst in numeric coulnm or not 

df[drug_columns] = df[drug_columns].apply(pd.to_numeric, errors="coerce")

# What are the total sales quantities for each drug category (ATC code)? 

total_sales = df[drug_columns].sum()
total_sales = total_sales.sort_values(ascending=False)
print(total_sales)

total_sales.plot(kind="bar", figsize=(10, 5))

plt.title("Total Sales by Drug Category")
plt.xlabel("ATC Category")
plt.ylabel("Total Sales Quantity")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#  Highest-selling individual drug brands?

months = ["2015-01", "2016-07", "2017-09"] 
for month in months:
    monthly_data = df[df["datum"].dt.to_period("M") == month]
sales = monthly_data[drug_columns].sum()
print("\nTop 3 categories:", month)
print(sales.nlargest(3))

#  Highest-selling category in 2017?
 
data_2017 = df[df["datum"].dt.year =="2017"]
sales_2017 = data_2017[drug_columns].sum()
print(sales_2017.sort_values(ascending=False))
print("\nHighest-selling category:")
print(sales_2017.idxmax())

#  Which drug category has the highest average daily sales?

average_sales = df[drug_columns].mean()
print(average_sales.sort_values(ascending=False))
print(average_sales.idxmax())

average_sales.sort_values().plot(
    kind="barh",
    figsize=(10, 5)
)

plt.title("Average Daily Sales by ATC Category")
plt.xlabel("Average Daily Sales")
plt.ylabel("ATC Category")
plt.tight_layout()
plt.show()

# Are respiratory drugs (R03) sold more during specific months? 


df["month"] = df["datum"].dt.month
r03_monthly = df.groupby("month")["R03"].mean()
print(r03_monthly)

r03_monthly.plot(
    kind="line",
    marker="o",
    figsize=(10, 5)
)

plt.title("Average Daily Respiratory Drug Sales by Month")
plt.xlabel("Month")
plt.ylabel("Average Daily Sales")
plt.xticks(range(1, 13))
plt.grid()
plt.tight_layout()
plt.show()




























