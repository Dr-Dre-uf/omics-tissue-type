import streamlit as st
import os

st.title("Fusion Tools Visualization")
st.write("This app displays the visualization created with Fusion Tools.")

# Get the port from the environment variable set by Streamlit Cloud
port = os.environ.get("PORT")
if port:
    visualization_url = f"http://localhost:{port}"
    st.components.v1.html(
        f'<iframe src="{visualization_url}" width="100%" height="600px"></iframe>',
        height=600,
    )
else:
    st.error("PORT environment variable not set. Please deploy to Streamlit Cloud.")