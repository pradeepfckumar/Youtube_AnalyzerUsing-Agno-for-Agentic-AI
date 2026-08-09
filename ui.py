import os
import streamlit as st
from youtube_analyzer import build_youtube

st.set_page_config(page_title="YouTube Video Analyzer", layout="centered")
st.title("AI YouTube Video Analyzer")

@st.cache_resource
def get_agent():
    return build_youtube()

agent = get_agent()
video = st.text_input("Enter YouTube Video Link")
button = st.button("Analyze Video")

if video and button:
    with st.spinner("Analyzing video..."):
        response = agent.run(f"Analyze the YouTube video at this link: {video}")

    st.markdown("Analysis Report of Video")
    st.markdown(response.content)

