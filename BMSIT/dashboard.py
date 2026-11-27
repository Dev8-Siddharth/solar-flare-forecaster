import streamlit as st
import pandas as pd

st.set_page_config(page_title="Solar Flare Forecaster", page_icon="☀️")
st.title("☀️ SW-2 | Solar Flare Probability Forecaster")
st.write("Predicting the chance of an M-class or stronger flare in the next 24 hours.")

try:
    df = pd.read_csv('dashboard_data.csv')
    latest = df.iloc[-1]
    
    prob = latest['predicted_prob']
    current_flux = latest['xray_flux']
    
    if prob < 0.2:
        risk, color = "LOW", "green"
    elif prob < 0.5:
        risk, color = "MODERATE", "orange"
    else:
        risk, color = "HIGH", "red"

    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Current X-ray Flux (W/m²)", value=f"{current_flux:.2e}")
        st.caption("M-class threshold is 1.00e-05")
    with col2:
        st.metric(label="24-Hour Flare Probability", value=f"{prob*100:.1f}%")

    st.markdown("---")
    st.markdown(f"<h1 style='text-align: center; color: {color};'>Current Risk Level: {risk}</h1>", unsafe_allow_html=True)
    
    st.subheader("Recent X-ray Flux")
    recent_data = df.tail(288).set_index('time')['xray_flux']
    st.line_chart(recent_data)

except FileNotFoundError:
    st.error("Data not found. Please run the Jupyter Notebook first.")