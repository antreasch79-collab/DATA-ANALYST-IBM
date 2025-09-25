import pandas as pd
import numpy as np
import yfinance as yf

tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")

tesla_data.reset_index(inplace=True)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 1000)

print(tesla_data.head())
print("\nColumns:", tesla_data.columns.tolist())
