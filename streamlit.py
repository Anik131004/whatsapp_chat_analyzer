import streamlit as st
import pandas as pd 
from chat_preprocessing import preprocess_chat_data
import helper

# from helper import get_stats
st.title("Whatsapp Chat Analyzer")
st.sidebar.title("Navigation")

with st.sidebar:
  uploaded_file = st.file_uploader("Upload whatsapp chat")
  st.success("file uploaded successfully")
  st.write("file name:" , uploaded_file.name)

raw_data = uploaded_file.read().decode("utf-8")
df = preprocess_chat_data(raw_data)
  


if uploaded_file is not None:
  user_list = df['user'].unique().tolist()
  user_list.sort()
  user_list.insert(0,"Overall")

  selected_user = st.sidebar.selectbox("select user" , user_list)
  if st.sidebar.button("Show Analysis"):
    
    
    num_messages , num_words , media_messages , filtered_df , number_links = helper.get_stats(df , selected_user)
    st.dataframe(filtered_df)
    col1 , col2 , col3 , col4 = st.columns(4) 

    with col1:
      st.metric("Total messages" , num_messages)
    with col2:
      st.metric("Total words" , num_words)
    with col3:
      st.metric("Total media" , media_messages)
    with col4:
      st.metric("Total URL" ,number_links)

