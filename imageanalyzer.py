import os
import streamlit as st
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

st.title("AI Image Analyzer")

# Upload image
image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

# Enter prompt
prompt = st.text_input("Ask a question about the image")

# Analyze image
if st.button("Analyze"):
    if image and prompt:
        img = Image.open(image)
        response = model.generate_content([prompt, img])

        st.image(img, caption="Uploaded Image")
        st.write("AI Answer:")
        st.write(response.text)
    else:
        st.warning("Please upload an image and enter a prompt.")
