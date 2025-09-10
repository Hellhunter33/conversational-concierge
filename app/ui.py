import streamlit as st
import requests

st.title("🍷 Napa Valley Conversational Concierge")

st.write("Ask about wines, tasting, weather, or recent wine news:")

query = st.text_input("Your question:")

if st.button("Ask"):
    if query.strip() != "":
        try:
            r = requests.post(
                "http://127.0.0.1:8001/agent/query",
                json={"query": query}
            )
            r.raise_for_status()
            answer = r.json().get("answer", "No answer returned.")
        except Exception as e:
            answer = f"Error: {e}"

        st.markdown(f"**Answer:** {answer}")
    else:
        st.warning("Please enter a question.")
