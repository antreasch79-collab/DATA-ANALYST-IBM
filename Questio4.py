import requests
import pandas as pd
from bs4 import BeautifulSoup
url_gme = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"
html_gme = requests.get(url_gme).text
soup_gme = BeautifulSoup(html_gme, "html.parser")
gme_revenue = pd.read_html(str(soup_gme))[1]
gme_revenue.columns = ["Date", "Revenue"]
gme_revenue["Revenue"] = gme_revenue["Revenue"].str.replace(r"[\$,]", "", regex=True)
gme_revenue = gme_revenue[gme_revenue["Revenue"] != ""].dropna()
gme_revenue["Revenue"] = pd.to_numeric(gme_revenue["Revenue"])
print(gme_revenue.tail().to_string(index=True))
print("✅ Last-row Revenue =", int(gme_revenue.tail(1)["Revenue"]))  # πρέπει να είναι 709
