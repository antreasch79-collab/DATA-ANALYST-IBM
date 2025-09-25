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
# --- Q5: Tesla dashboard (Plotly) ---

# 1) Φόρτωσε Tesla stock data από yfinance (αν δεν το έχεις ήδη πιο πάνω)
import yfinance as yf
import pandas as pd
tesla = yf.Ticker("TSLA")
tesla_data = tesla.history(period="max")
tesla_data.reset_index(inplace=True)

# 2) Plotly imports & renderer
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio
pio.renderers.default = "browser"   # Σε PyCharm ανοίγει σε browser (μπορείς "iframe" σε Jupyter)

# 3) Βεβαιώσου ότι οι στήλες είναι σωστές + μετέτρεψε Date σε datetime
assert {"Date","Close"}.issubset(tesla_data.columns), "tesla_data πρέπει να έχει Date & Close"
assert {"Date","Revenue"}.issubset(tesla_revenue.columns), "tesla_revenue πρέπει να έχει Date & Revenue"

tesla_data["Date"] = pd.to_datetime(tesla_data["Date"], errors="coerce")
tesla_revenue["Date"] = pd.to_datetime(tesla_revenue["Date"], errors="coerce")

# 4) Συνάρτηση dashboard όπως τη θέλει το rubric (2 subplots + range slider)
def make_graph(stock_data, revenue_data, stock_title):
    s = stock_data[stock_data["Date"] <= "2021-06-14"].copy()
    r = revenue_data[revenue_data["Date"] <= "2021-04-30"].copy()

    fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                        subplot_titles=("Historical Share Price", "Historical Revenue"),
                        vertical_spacing=0.15)

    fig.add_trace(
        go.Scatter(x=s["Date"], y=s["Close"].astype(float), name="Share Price"),
        row=1, col=1
    )
    fig.add_trace(
        go.Scatter(x=r["Date"], y=r["Revenue"].astype(float), name="Revenue"),
        row=2, col=1
    )

    fig.update_xaxes(title_text="Date", row=1, col=1)
    fig.update_yaxes(title_text="Price (USD)", row=1, col=1)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Revenue (US Millions)", row=2, col=1)

    fig.update_layout(
        title=stock_title,
        height=900,
        showlegend=False,
        xaxis_rangeslider_visible=True
    )
    fig.show()

# 5) Κάλεσέ το για το Q5 (Tesla)
make_graph(tesla_data, tesla_revenue, "Tesla")

# (προαιρετικό) self-checks για το rubric
print("Earliest stock date:", tesla_data["Date"].min())
print("Earliest revenue date:", tesla_revenue["Date"].min())
