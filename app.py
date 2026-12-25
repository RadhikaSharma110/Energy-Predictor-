import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------
# Absolute paths to your CSVs
# -----------------------
actual_path = r"C:\Users\Radhika Gaur\OneDrive\Desktop\energy_predictor\data\hourlyLoadDataIndia.csv"
forecast_path = r"C:\Users\Radhika Gaur\OneDrive\Desktop\energy_predictor\data\hourly_load_forecast.csv"

# -----------------------
# Load CSVs safely
# -----------------------
try:
    actual = pd.read_csv(actual_path)
except FileNotFoundError:
    st.error(f"Actual load file not found at {actual_path}")
    st.stop()

try:
    forecast = pd.read_csv(forecast_path)
except FileNotFoundError:
    st.error(f"Forecast file not found at {forecast_path}")
    st.stop()

# -----------------------
# Convert datetime columns
# -----------------------
actual['datetime'] = pd.to_datetime(actual['datetime'], errors='coerce')
forecast['ds'] = pd.to_datetime(forecast['ds'], errors='coerce')

# -----------------------
# Sidebar: Date range selection
# -----------------------
st.sidebar.header("Select Date Range")
start_date = st.sidebar.date_input("Start Date", actual['datetime'].min().date())
end_date = st.sidebar.date_input("End Date", actual['datetime'].max().date())

# Filter data based on selected date range
actual_filtered = actual[(actual['datetime'].dt.date >= start_date) & (actual['datetime'].dt.date <= end_date)]
forecast_filtered = forecast[(forecast['ds'].dt.date >= start_date) & (forecast['ds'].dt.date <= end_date)]

# -----------------------
# Plot Actual vs Forecast Load
# -----------------------
st.subheader("Actual vs Forecasted Load")
fig, ax = plt.subplots(figsize=(15,6))
ax.plot(actual_filtered['datetime'], actual_filtered['load'], label='Actual Load', color='blue')
ax.plot(forecast_filtered['ds'], forecast_filtered['yhat'], label='Forecast Load', color='red', alpha=0.7)
ax.set_xlabel("Datetime")
ax.set_ylabel("Load (MW)")
ax.legend()
st.pyplot(fig)

# -----------------------
# Display Data Tables
# -----------------------
st.subheader("Actual Load Data")
st.dataframe(actual_filtered)

st.subheader("Forecasted Load Data")
st.dataframe(forecast_filtered)

st.success("Dashboard loaded successfully!")

