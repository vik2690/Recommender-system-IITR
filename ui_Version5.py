import streamlit as st
import requests

st.set_page_config(page_title="💹 ML Investment Recommender", layout="centered")

st.markdown("# 💹 Investment Recommendation System (ML Based)")

with st.form("input_form"):
    col1, col2 = st.columns(2)
    with col1:
        age = st.slider("Your Age", 18, 70, 30)
        risk = st.selectbox("Risk Tolerance", ["low", "medium", "high"])
        family_size = st.number_input("Family Size", min_value=1, max_value=10, value=1)
    with col2:
        goal = st.selectbox("Investment Goal", ["retirement", "education", "wealth", "emergency"])
        current_debt = st.number_input("Total Current Debt ($)", min_value=0, value=0, step=1000)
    submitted = st.form_submit_button("Get Recommendation")

if submitted:
    payload = {
        "age": age,
        "risk_tolerance": risk,
        "family_size": family_size,
        "goal": goal,
        "current_debt": current_debt
    }
    st.info("Finding best financial instrument for you...")
    try:
        response = requests.post("http://localhost:5000/recommend", json=payload, timeout=10)
        if response.status_code == 200:
            results = response.json()
            if results:
                st.success(f"Recommended Instrument: **{results[0]['instrument'].title()}**")
                st.markdown(f"📝 {results[0]['description']}")
            else:
                st.warning("No recommendation found. Try adjusting your inputs.")
        else:
            st.error("API error. Try again later.")
    except Exception as e:
        st.error(f"Request failed: {e}")

st.markdown("""
---
_Created as a college assignment. Demo only._
""")