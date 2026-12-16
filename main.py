import pandas as pd # import pandas
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# uploading the data file so we can make the charts 
sale_file = pd.read_csv("data/sales_data.csv")
#print(sale_file.head()) # shows first 5 examples

sale_file_shape = sale_file.shape
#print(sale_file_shape) # (300, 8) shows 300 rows and * columns

# converting sale_file order date to for monthly analysis 
sale_file["order_date"] = pd.to_datetime(sale_file["order_date"])

# verify conversion 
#print(sale_file.head().info())

# organizing the data 
#calculating total rev 

total_revenue = sale_file["revenue"].sum()
#print(total_revenue)

#calc average_rev
average_revenue = sale_file["revenue"].mean()
#print(average_revenue)

# highest and lowest order
highest_order = sale_file["revenue"].max()
lowest_order = sale_file["revenue"].min()

#print(highest_order)
#print(lowest_order)

# rev by product task
total_rev_product = sale_file.groupby("product")["revenue"].sum()
#print(total_rev_product)

# sorting values from highest to lowest 
sort_products_rev = total_rev_product.sort_values(ascending=False)
#print(sort_products_rev)

# revenne by category 
category_rev_group = sale_file.groupby("category")["revenue"].sum()
#print(category_rev_group)

sort_category_rev = category_rev_group.sort_values(ascending=False)
#print(sort_category_rev)

# revenue by region
rev_region_group = sale_file.groupby("region")["revenue"].sum()
#print(rev_region_group)

sort_region_rev = rev_region_group.sort_values(ascending=False)
#print(sort_region_rev)

# Monthly Rev
month_od = sale_file["order_date"].dt.month
grouping_month_values = sale_file.groupby(month_od)["revenue"].sum()
#print(grouping_month_values)

sort_monthly_rev = grouping_month_values.sort_values(ascending=False)
#print(sort_monthly_rev)

# CREATING THE VIS THE CHARTS NOW

# sort_products_rev bar chart
plt.figure(figsize=(12,10))
plt.title("Total Revenue by Product")
bar_label_fig = plt.bar(sort_products_rev.index, sort_products_rev.values)
plt.bar_label(bar_label_fig, fmt=ticker.StrMethodFormatter("${x:,.2f}"))
plt.xlabel("Product")
plt.ylabel("Revenue")
plt.grid(axis="y")
plt.gca().set_axisbelow(True)
ax = plt.gca()
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("${x:,.2f}"))
plt.tight_layout()
plt.savefig("images/total_revenue_by_product.png")
plt.show()

# sort_category_rev Bar chart
plt.figure(figsize=(12,10))
plt.title("Total Revenue by Category")
bar_label_fig = plt.bar(sort_category_rev.index, sort_category_rev.values)
plt.bar_label(bar_label_fig, fmt=ticker.StrMethodFormatter("${x:,.2f}"))
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.grid(axis="y")
plt.gca().set_axisbelow(True)
ax = plt.gca()
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("${x:,.2f}"))
plt.tight_layout()
plt.savefig("images/total_revenue_by_category.png")
plt.show()

# sort_region_rev Bar chart
plt.figure(figsize=(12,10))
plt.title("Total Revenue by Region")
bar_label_fig = plt.bar(sort_region_rev.index, sort_region_rev.values)
plt.bar_label(bar_label_fig, fmt=ticker.StrMethodFormatter("${x:,.2f}"))
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.grid(axis="y")
plt.gca().set_axisbelow(True)
ax = plt.gca()
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("${x:,.2f}"))
plt.tight_layout()
plt.savefig("images/total_revenue_by_region.png")
plt.show()

# sort_monthly_rev Line chart
plt.figure(figsize=(12,10))
plt.title("Monthly Values")
plt.plot(grouping_month_values.index, grouping_month_values.values, marker="o")
plt.xlabel("Months")
plt.xticks([1,2,3,4,5,6,7,8,9,10,11,12],
           ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
plt.ylabel("Revenue ($)")
for xx,yy in zip(grouping_month_values.index, grouping_month_values.values):
    plt.text(xx,
             yy + 3,
             f'${yy:,.2f}',
             ha="left",
             va="center")
plt.grid(axis="y")
ax = plt.gca()
ax.yaxis.set_major_formatter(ticker.StrMethodFormatter("${x:,.2f}"))
plt.tight_layout()
plt.savefig("images/monthly_values.png")
plt.show()

# june office rev by product review date for the month
date_month_filter = sale_file["order_date"].dt.month

# filter for june product
filter_product_june = sale_file[(date_month_filter == 6) &
                                (sale_file["category"] == "Office")]
#print(filter_product_june)

# gather info for month of june
june_filter_products = filter_product_june.groupby("product")["revenue"].sum().sort_values(ascending=False)
#print(june_filter_products)

# creating pie chart
plt.figure(figsize=(12,10))
plt.title("June Product Revenue")
label_june= june_filter_products.index
size = june_filter_products.values
plt.pie(size, labels=label_june, autopct="%1.1f%%")
plt.tight_layout()
plt.savefig("images/june_product_revenue.png")
plt.show()