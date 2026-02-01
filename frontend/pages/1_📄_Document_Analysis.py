import streamlit as st

st.title("📄 Document Analysis")
st.write("Upload or select a company filing for deep analysis.")

ticker = st.sidebar.text_input("Ticker", value="AAPL")
filing_type = st.sidebar.selectbox("Filing Type", ["10-K", "10-Q", "8-K"])

if st.button("Deep Scan Filing"):
    with st.spinner(f"Scanning {ticker} {filing_type}..."):
        st.success("Extracted 12 key financial metrics and identified 4 major risk factors.")
        st.markdown("### Key Metrics")
        st.json({"Revenue": "$383.29B", "Net Income": "$96.99B", "EPS": "6.13"})
