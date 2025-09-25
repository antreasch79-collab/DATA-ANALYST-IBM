import pandas as pd
import requests
from bs4 import BeautifulSoup

# Tesla revenue file από το course
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/revenue.htm"

html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")

# Βρίσκουμε τον σωστό πίνακα Tesla Revenue (είναι ο 1ος με Date/Revenue)
tesla_revenue = pd.read_html(str(soup))[1]
tesla_revenue.columns = ["Date", "Revenue"]

# Καθαρισμός δεδομένων
tesla_revenue["Revenue"] = tesla_revenue["Revenue"].str.replace(r"[\$,]", "", regex=True)
tesla_revenue = tesla_revenue[tesla_revenue["Revenue"] != ""].dropna()
tesla_revenue["Revenue"] = pd.to_numeric(tesla_revenue["Revenue"])

# Εμφάνιση τελευταίων 5 γραμμών
print(tesla_revenue.tail())
