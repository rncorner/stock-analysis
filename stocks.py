import streamlit as st
import yfinance as yf
import altair as alt
import pandas as pd

st.set_page_config(page_title="Stock Dashboard", layout="wide")
query = st.text_input("Enter a ticker or company", "NVDA").upper()
try:
    ticker = yf.Search(query).quotes[0]['symbol']
except:
    ticker = query
st.title(f"{ticker} Stock Dashboard")

data = yf.download(ticker, start="2000-01-01", multi_level_index=False)
if data.empty:
    st.error("Couldn't find the ticker. Try something like AAPL or TSLA.")
    st.stop()
close = data["Close"]

years = close.index.year.unique()
options = ["All time"] + list(years)
year = st.select_slider("Year", options=options,value ="All time")
ma50 = close.rolling(50).mean()

filtered = close if year == "All time" else close[close.index.year == year]
startprice = filtered.iloc[0]
endprice = filtered.iloc[-1]
totalreturn = ((endprice / startprice)-1) * 100
lowestprice = filtered.min()
lowestdate = filtered.idxmin().date() 
highestprice = filtered.max()
highestdate = filtered.idxmax().date() 

col1, col2, col3 = st.columns(3)
col1.metric("Start Price", f"${startprice:.2f}")
col2.metric("End Price", f"${endprice:.2f}")
col3.metric("Total return", f"{totalreturn:.1f}%")
col4, col5 = st.columns(2)
col4.metric("Highest close", f"${highestprice:.2f} on {highestdate}")
col5.metric("Lowest close", f"${lowestprice:.2f} on {lowestdate}")
st.subheader("Price over time")
chart_data = pd.DataFrame({
    "Price": filtered,
    "50-Day MA": ma50[filtered.index]
})

chart = alt.Chart(
    chart_data.reset_index().melt(
        id_vars="Date",
        var_name="Metric",
        value_name="Stock Value"
    )
).mark_line().encode(
    x="Date:T",
    y="Stock Value:Q",
    color=alt.Color(
        "Metric:N",
        scale=alt.Scale(
            domain=["Price", "50-Day MA"],
            range=["#F17DB3", "#68ABF4"]
        )
    )
)

st.altair_chart(chart, use_container_width=True)