import streamlit as st
import requests

st.title("🎤 AI Meeting Assistant")

audio = st.file_uploader("Upload Meeting Audio")

if audio:
    if st.button("Process"):
        files = {"file": audio.getvalue()}
        res = requests.post("http://localhost:8000/process-meeting", files=files)
        st.write("Status:", res.status_code)
        st.write("Raw response:", res.text)  # add this
        data = res.json()                     # original line