import streamlit as st
import requests
from datetime import datetime, date, time
import pandas as pd

st.title("Barbershop Foglalás")

times = ["8:00", "8:40", "9:20", "10:00",
         "10:40", "11:20", "12:00", "12:40",
         "13:20", "14:40", "15:20", "16:00",
         "16:40"]

col1, col2 = st.columns(2)

with col1:
    first = st.text_input("Keresztnév")
    date_in = st.date_input("Dátum")

with col2:
    last = st.text_input("Vezetéknév")
    time_in = st.selectbox("Időpont:", times)

if st.button("Foglalás küldése"):
    time_obj = datetime.strptime(time_in, "%H:%M")
    payload = {
        "first_name": first,
        "last_name": last,
        "date": str(date_in),
        "time": time_obj.strftime("%H:%M:%S")
    }
    r = requests.post("http://localhost:8000/book", json=payload)
    st.write(r.json())

if st.button("Foglalások listája"):
    r = requests.get("http://localhost:8000/appointments")
    data = r.json()
    st.table(data)

    if data:
        st.subheader("Foglalások statisztikája")

        df = pd.DataFrame(data)
        chart_data = df['Időpont'].value_counts()
        st.bar_chart(chart_data)

if st.button("Adatbázis ürítése"):
    r = requests.delete("http://localhost:8000/appointments")
    st.write(r.json())

