
# main.py
# Streamlit DG interface – RED / BLACK / WHITE theme

import streamlit as st
import pandas as pd
from model import simulate_bank
from commentary import dg_commentary

st.set_page_config(page_title="SGCI DG Simulator", layout="wide")

st.markdown("""
<style>
body {background-color: #ffffff;}
h1, h2, h3 {color: #b30000;}
</style>
""", unsafe_allow_html=True)

st.title("SGCI – DG Strategic Simulator (FCFA)")

st.markdown("### How the DG should use this tool")
st.info("Change ONE decision at a time. Observe impacts on profit, risk and capital.")

# Decisions
growth = st.slider("Loan growth", -0.1, 0.2, 0.05)
cost_effort = st.slider("Cost efficiency effort", 0.0, 0.3, 0.05)
green_share = st.slider("Green financing share", 0.0, 0.4, 0.1)

mix = {
    "Retail": st.slider("Retail mix", 0.2, 0.6, 0.4),
    "PME": st.slider("PME mix", 0.1, 0.4, 0.3),
    "Corporate": st.slider("Corporate mix", 0.1, 0.4, 0.3)
}

macro = {
    "growth_shock": st.slider("Macro growth shock", -0.1, 0.05, 0.0),
    "pd_shock": st.slider("Macro risk shock", 0.0, 0.05, 0.0)
}

decisions = {
    "growth": growth,
    "cost_effort": cost_effort,
    "green_share": green_share,
    "mix": mix
}

state = {
    "encours": 2_500_000_000_000,  # FCFA
    "capital": 300_000_000_000     # FCFA
}

results = simulate_bank(state, decisions, macro, 5)
df = pd.DataFrame(results)

st.subheader("Simulation Results")
st.dataframe(df)

st.subheader("DG Commentary")
for c in dg_commentary(results[-1]):
    st.warning(c)
