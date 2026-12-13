import pandas as pd # import pandas
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# uploading the data file so we can make the charts 
sale_file = pd.read_csv("data/sales_data.csv")
print(sale_file.head())