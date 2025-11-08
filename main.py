import streamlit as st
import pandas as pd
from utils.data_loader import load_data
from app.components.cards import render_kpis
from app.components.charts import render_status_pie, render_occupancy_line, render_prediction
from app.components.sentiment_ui import sentiment_panel

st.set_page_config(page_title="Smart Hotel Dashboard", layout="wide")

# Load CSS
with open("app/styles.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Load data
df = load_data("data/hotel_data.csv")

# Sidebar filters
st.sidebar.header("Filters")
min_date = df['date'].min().date()
max_date = df['date'].max().date()
date_range = st.sidebar.date_input("Booking date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
room_types = st.sidebar.multiselect("Room type", options=df['room_type'].unique().tolist(), default=df['room_type'].unique().tolist())
min_rating = st.sidebar.slider("Minimum rating", 1, 5, 3)

start_date = pd.to_datetime(date_range[0])
end_date = pd.to_datetime(date_range[1])
mask = (df['date'] >= start_date) & (df['date'] <= end_date) & (df['room_type'].isin(room_types)) & (df['rating'] >= min_rating)
df_f = df[mask].copy()

# Header
st.markdown("<h1>🏨 Smart Hotel Dashboard</h1>", unsafe_allow_html=True)

# KPI Cards
render_kpis(df_f)

# Charts
col1, col2 = st.columns([1, 1])
with col1:
    render_status_pie(df_f)
with col2:
    render_occupancy_line(df_f)

render_prediction(df)

st.markdown("<br>", unsafe_allow_html=True)
sentiment_panel()
