# =========================
# Q6 — Plot GameStop Stock Graph (Full)
# =========================
import warnings; warnings.filterwarnings("ignore", category=FutureWarning)

import pandas as pd
import yfinance as yf
import requests
from bs4 import BeautifulSoup, XMLParsedAsHTMLWarning
warnings.filterwarnings("ignore", category=XMLParsedAsHTMLWarning)

# ---- Plotly setup ----
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio
pio.renderers.default = "browser"   # σε Jupyter βάλε "iframe"

# ---- 1) Load GME stock data (yfinance) ----
gme = yf.Ticker("GME")
gme_data = gme.history(period="max")
gme_data.reset_index(inplace=True)
gme_data["Date"] = pd.to_datetime(gme_data["Date"], errors="coerce")

# ---- 2) Load GME revenue (course files, with fallback) ----
URL_PRIMARY = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/gme_revenue.htm"
URL_FALLBACK = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-PY0220EN-SkillsNetwork/labs/project/stock.html"

def load_gme_revenue():
    # προσπαθώ το dedicated gme_revenue.htm
    try:
        r = requests.get(URL_PRIMARY, timeout=20)
        if r.ok:
            tables = pd.read_html(r.text)       # απαιτεί lxml ή html5lib
            df = tables[0].copy()
        else:
            raise ValueError(f"primary returned {r.status_code}")
    except Exception:
        # fallback: stock.html, 2ος πίνακας είναι το GME Revenue
        r2 = requests.get(URL_FALLBACK, timeout=20)
        r2.raise_for_status()
        tables2 = pd.read_html(r2.text)
        df = tables2[1].copy()
    # καθαρισμός
    df.columns = ["Date", "Revenue"]
    df["Revenue"] = df["Revenue"].astype(str).str.replace(r"[\$,]", "", regex=True)
    df = df[df["Revenue"] != ""].dropna()
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")
    return df

gme_revenue = load_gme_revenue()

# ---- 3) Quick rubric checks (να φαίνονται και στην κονσόλα) ----
assert {"Date", "Close"}.issubset(gme_data.columns), "gme_data must have Date & Close"
assert set(gme_revenue.columns) == {"Date", "Revenue"}, "gme_revenue must be Date & Revenue"
print("Last 5 rows of GME revenue:\n", gme_revenue.tail().to_string(index=True))
print("✅ Last-row Revenue (should be 709):", int(gme_revenue.tail(1)["Revenue"]))
print("✅ Earliest stock date (should be <= 2006):", gme_data["Date"].min())

# ---- 4) Plotly dashboard function (2 subplots + range slider) ----
def make_graph(stock_data, revenue_data, stock_title):
    # ίδιο cutoff με το assignment
    s = stock_data[stock_data["Date"] <= "2021-06-14"].copy()
    r = revenue_data[revenue_data["Date"] <= "2021-04-30"].copy()

    fig = make_subplots(
        rows=2, cols=1, shared_xaxes=True,
        subplot_titles=("Historical Share Price", "Historical Revenue"),
        vertical_spacing=0.15
    )

    fig.add_trace(go.Scatter(x=s["Date"], y=s["Close"].astype(float), name="Share Price"), row=1, col=1)
    fig.add_trace(go.Scatter(x=r["Date"], y=r["Revenue"].astype(float), name="Revenue"), row=2, col=1)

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

# ---- 5) Call for Q6 ----
make_graph(gme_data, gme_revenue, "GameStop")
