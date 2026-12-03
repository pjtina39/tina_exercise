import streamlit as st
import pandas as pd

option = st.selectbox(
    "Select a model you want to run",
    ("trf", "small", "large"),
)

st.write("You selected:", option)


if option == "trf":  
    load_path = "../tina-exercise-1-ner/data/ner_result_en_core_web_trf_metaflow.json"
    model_name = "en_core_web_trf"

elif option == "large":
    load_path = "../tina-exercise-1-ner/data/ner_result_en_core_web_lg_metaflow.json"
    model_name = "en_core_web_lg"

elif option == "small":
    load_path = "../tina-exercise-1-ner/data/ner_result_en_core_web_trf_metaflow.json"
    model_name = "en_core_web_sm"

df = pd.read_json(load_path, orient='records', lines=True)

#JSON file for large model exceeds the size limit, select sample 
sample_size = st.slider(
    "Select number of rows to display (max {} rows)".format(len(df)),
    min_value=100,
    max_value=min(len(df), 10000),
    step=100,
    value=1000,
)

# Sample and display
sampled_df = df.sample(n=sample_size, random_state=42)
st.write(sampled_df)




