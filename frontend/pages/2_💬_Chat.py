import streamlit as st

st.title("💬 Financial Co-Pilot Chat")
st.write("Ask anything about market trends, company performance, or economic indicators.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What is NVIDIA's competitive advantage in AI?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = f"Based on latest 10-K and market reports, NVIDIA's primary competitive advantage lies in its software ecosystem (CUDA) and its high-performance Hopper/Blackwell architectures..."
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})
