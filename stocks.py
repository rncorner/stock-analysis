import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
st.set_page_config(page_title="Stock Dashboard", page_icon="🌸", layout="wide")
ticker = st.text_input("Enter a stock ticker", "NVDA").upper()
st.title(f"{ticker} Stock Dashboard")

data = yf.download(ticker, start="2000-01-01", multi_level_index=False)
if data.empty:
    st.error("Couldn't find the ticker. Try something like AAPL or TSLA.")
    st.stop()
close = data["Close"]

startprice = close.iloc[0]
endprice = close.iloc[-1]
col1, col2, col3 = st.columns(3)
col1.metric("Start Price", f"${startprice:.2f}")
col2.metric("End Price", f"${endprice:.2f}")
totalreturn = ((endprice / startprice)-1) * 100
col3.metric("Total return", f"{totalreturn:.1f}%")
highestprice = close.max()
highestdate = close.idxmax().date() 
col4, col5 = st.columns(2)
col4.metric("Highest close", f"${highestprice:.2f} on {highestdate}")
lowestprice = close.min()
lowestdate = close.idxmin().date() 
col5.metric("Lowest close", f"${lowestprice:.2f} on {lowestdate}")
st.subheader("Price over time")
years = close.index.year.unique()
options = ["All time"] + list(years)
year = st.select_slider("Year", options=options,value ="All time")
if year == "All time":
    st.line_chart(close, color = "#F17DB3")
else:
    st.line_chart(close[close.index.year == year],color ="#E75A9B" )
