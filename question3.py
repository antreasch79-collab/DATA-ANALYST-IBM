import yfinance as yf
import pandas as pd

gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)

print(gme_data.head().to_string(index=True))
print("Q3 first-row High =", float(gme_data.loc[0, "High"]))  # πρέπει 1.693350
