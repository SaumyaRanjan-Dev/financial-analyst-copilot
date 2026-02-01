import streamlit as st

st.title("📝 Investment Reports")
st.write("Generate and view institutional-grade investment theses.")

ticker = st.text_input("Ticker Symbol", placeholder="e.g. TSLA")
report_type = st.selectbox("Report Type", ["Investment Thesis", "Earnings Review", "Risk Assessment"])

if st.button("Generate Report"):
    with st.spinner(f"Agents are drafting {report_type} for {ticker}..."):
        st.success("Report Generated!")
        st.markdown(f"## {report_type}: {ticker}")
        st.markdown("""
        ### Executive Summary
        Tesla continues to lead the EV market but faces increasing competition and margin pressure...
        
        ### Bull Case
        - Dominant market share in US/Europe
        - Energy storage business scaling rapidly
        
        ### Bear Case
        - Margin compression from price cuts
        - Cybertruck production ramp risks
        """)
        st.button("Download PDF")
