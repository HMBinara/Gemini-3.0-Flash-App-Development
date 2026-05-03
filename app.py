import streamlit as st
import os
from PIL import Image 
import google.generativeai as genai
from dotenv import load_dotenv
load_dotenv() # .env file එක load කරනවා

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Gemini response ලබා ගන්නා function එක
def get_gemini_response(input_text, image):
    # වීඩියෝවේ පෙන්වන Gemini 3 (Flash Preview) මාදිලිය
    model = genai.GenerativeModel('models/gemini-3-flash-preview') 
    
    if input_text != "":
        response = model.generate_content([input_text, image])
    else:
        response = model.generate_content(image)
        
    return response.text

# Streamlit Page Setup
st.set_page_config(page_title="Gemini-3-Flash-Preview", page_icon=":robot_face:", layout="wide")
st.header("Gemini-3-Flash-Preview")

# User Input
input_prompt = st.text_input("Enter your text here:", key='input')
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"], key='image')

image = "" 

if uploaded_file is not None:
    image = Image.open(uploaded_file) 
    st.image(image, caption='Uploaded Image', use_container_width=True) 

submit = st.button("Generate Response about the image using Gemini-3-LLM")

# Submit Button එක click කළ විට
if submit:
    if uploaded_file is not None:
        response = get_gemini_response(input_prompt, image)
        st.subheader("Gemini-3 LLM Response:")
        st.write(response)
    else:
        st.warning("Please upload an image first!")