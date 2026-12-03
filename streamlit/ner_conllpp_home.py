import streamlit as st
import pandas as pd

option = st.selectbox(
    "Select a model you want to see",
    ("trf", "small", "large"),
)

st.write("You selected:", option)


if option == "trf":  
    load_path = "../tina-exercise-1-ner/data/metrics_trf.csv"
    model_name = "en_core_web_trf"

elif option == "large":
    load_path = "../tina-exercise-1-ner/data/metrics_lg.csv"
    model_name = "en_core_web_lg"

elif option == "small":
    load_path = "../tina-exercise-1-ner/data/metrics_sm.csv"
    model_name = "en_core_web_sm"

#load csv
try:
    df = pd.read_csv(load_path, index_col=0)
    st.write(f"Metrics for {model_name}:")
    st.dataframe(df)
except Exception as e:
    st.error(f"Could not load metrics file: {e}")