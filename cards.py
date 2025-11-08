import streamlit as st

def render_kpis(df):
    k1, k2, k3, k4 = st.columns(4)
    total = len(df)
    booked = int(df['is_booked'].sum()) if total > 0 else 0
    vacant = total - booked
    avg_rating = round(df['rating'].mean(), 2) if total > 0 else 0
    cancel_rate = round(df['is_canceled'].mean() * 100, 2) if total > 0 else 0

    with k1:
        st.metric("Booked Rooms", booked)
    with k2:
        st.metric("Vacant Rooms", vacant)
    with k3:
        st.metric("Average Rating", avg_rating)
    with k4:
        st.metric("Cancellation Rate (%)", cancel_rate)
