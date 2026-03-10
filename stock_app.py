import streamlit as st
import yfinance as yf

st.title("Stock Price Web App")

ticker = st.text_input("Enter Stock Ticker", "AAPL")

data = yf.download(ticker, period="1y")

st.subheader("Stock Data")
st.write(data)

st.subheader("Closing Price Chart")
st.line_chart(data["Close"])

