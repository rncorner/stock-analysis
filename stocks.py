import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt
st.set_page_config(page_title="Stock Dashboard", layout="wide")
ticker = st.text_input("Enter a stock ticker", "NVDA").upper()
st.title(f"{ticker} Stock Dashboard")

data = yf.download(ticker, start="2000-01-01", multi_level_index=False)
if data.empty:
    st.error("Couldn't find the ticker. Try something like AAPL or TSLA.")
    st.stop()
close = data["Close"]

years = close.index.year.unique()
options = ["All time"] + list(years)
year = st.select_slider("Year", options=options,value ="All time")
ma50 = close.rolling(50)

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
st.line_chart("{"Price": filtered, "50-Day MA": ma50[filtered.index], color="#F17DB3"})"})