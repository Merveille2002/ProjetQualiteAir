import streamlit as st
import pandas as pd

def user_input():
    temp = st.sidebar.slider('Temperature',-10.0,50.0,25.0)
    hum = st.sidebar.slider('Humidity',0.0,100.0,50.0)
    pm25 = st.sidebar.slider('PM2.5',0.0,500.0,50.0)
    pm10 = st.sidebar.slider('PM10',0.0,500.0,80.0)
    no2 = st.sidebar.slider('NO2',0.0,200.0,30.0)
    so2 = st.sidebar.slider('SO2',0.0,200.0,20.0)
    co = st.sidebar.slider('CO',0.0,10.0,1.0)
    prox = st.sidebar.slider('Proximite_zones_industrielles',0.0,20.0,5.0)
    dens = st.sidebar.slider('Densite_population',0.0,1000.0,300.0)

    data = {
        'Temperature':temp,
        'Humidity':hum,
        'PM2.5':pm25,
        'PM10':pm10,
        'NO2':no2,
        'SO2':so2,
        'CO':co,
        'Proximite_zones_industrielles':prox,
        'Densite_population':dens
    }

    return data