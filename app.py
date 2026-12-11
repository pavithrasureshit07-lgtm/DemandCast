from pathlib import Path
import streamlit as st
import joblib
from src.model import forecast

ROOT = Path(__file__).resolve().parent
MODEL = ROOT / "models/demand_model.joblib"
st.set_page_config(page_title="DemandCast", page_icon="📦")
st.title("DemandCast")
st.caption("A lightweight sales-demand forecasting demo.")
if not MODEL.exists():
    st.warning("Model not found. Run: python train.py")
    st.stop()
model = joblib.load(MODEL)
c1, c2 = st.columns(2)
with c1:
    month = st.slider("Forecast month", 1, 12, 6)
    promo = st.selectbox("Promotion", [0, 1], format_func=lambda x: "Yes" if x else "No")
    price = st.number_input("Product price", min_value=1.0, value=10.0)
with c2:
    temp = st.slider("Average temperature (°C)", -5, 45, 25)
    holiday = st.selectbox("Holiday season?", [0, 1], format_func=lambda x: "Yes" if x else "No")
if st.button("Forecast demand", type="primary"):
    units = forecast(model, month, promo, price, temp, holiday)
    st.metric("Estimated units", f"{units:,.0f}")
st.info("Forecasts are based on a tiny illustrative dataset. Use real historical sales data for meaningful results.")
