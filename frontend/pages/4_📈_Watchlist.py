import streamlit as st
import pandas as pd

st.title("📈 Watchlist")
st.write("Monitor your target companies and receive AI-driven alerts.")

data = {
    "Ticker": ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"],
    "Price": [192.53, 374.21, 142.12, 145.34, 495.22],
    "Sentiment": ["Bullish", "Neutral", "Bullish", "Bearish", "Strong Bull"],
    "Alerts": ["10-K released", "No news", "Earnings in 3 days", "Negative news", "Price targets raised"]
}
df = pd.DataFrame(data)

st.table(df)

new_ticker = st.text_input("Add to Watchlist")
if st.button("Add"):
    st.toast(f"Added {new_ticker} to your watchlist.")
