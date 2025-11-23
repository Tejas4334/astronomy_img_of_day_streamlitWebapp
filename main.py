import streamlit as st
import requests

st.set_page_config(layout="wide")
url = "https://api.nasa.gov/planetary/apod?"\
      "api_key=IKGmIUnc6t8n9Y32ph0YN5NX6zCd8vlMgvOH9v05"
response = requests.get(url)

content = response.json()
img_url = content["url"]
content_text = content["explanation"]

img_response = requests.get(img_url)
img_content = img_response.content

st.text(content["date"])

st.title(content["title"])
st.image(img_url)
st.write(content_text)

filepath = f"images/{content["date"]}.png"

with open(filepath,'wb') as file:
      file.write(img_content)
