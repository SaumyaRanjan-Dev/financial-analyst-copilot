import streamlit as st
import os

st.set_page_config(
    page_title="Financial Analyst Co-Pilot",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1E3A5F;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #64748b;
        margin-bottom: 2rem;
    }
    .card {
        padding: 1.5rem;
        border-radius: 0.5rem;
        background-color: #f8fafc;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.image("https://www.gstatic.com/lamda/images/gemini_sparkle_v002_d47353047328dfde175e.svg", width=50)
st.sidebar.title("Co-Pilot Navigation")

# Main Content
st.markdown('<p class="main-header">📊 Financial Analyst Co-Pilot</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Institutional-grade financial intelligence powered by Gemini 3</p>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card"><h3>Latest Filings</h3><p>Apple (AAPL) - 10-K released yesterday</p></div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card"><h3>Market Sentiment</h3><p>Overall: Bullish (0.72)</p></div>', unsafe_allow_html=True)

with col3:
    st.markdown('<div class="card"><h3>Top Risks</h3><p>Supply chain, Geopolitical tension</p></div>', unsafe_allow_html=True)

st.divider()

ticker = st.text_input("Analyze a Company (Ticker)", placeholder="e.g. MSFT")
if ticker:
    st.info(f"Analyzing {ticker}... Agents are gathering data from SEC, Yahoo Finance, and News sources.")
    # In a full app, this would trigger the backend analysis
