import streamlit as st
from PIL import Image
import openai

openai.api_key = "enter your api_key"

MAX_IMAGE_SIZE_MB = 2  # max image size allowed in MB

def ask_openai(messages):
    response = openai.chat.completions.create(
        model="gpt-4o-mini",  # or gpt-3.5-turbo
        messages=messages
    )
    return response.choices[0].message.content

st.title("Your Market Assistant Chatbot")
st.markdown("This chatbot only answers questions related to food items and groceries.")

st.markdown(f"**Note:** Maximum image upload size is {MAX_IMAGE_SIZE_MB} MB.")

if 'chat' not in st.session_state:
    # Initialize with system prompt to define bot behavior
    st.session_state.chat = [
        {"role": "system", "content": "You are a helpful market assistant chatbot that gives detailed answers only about market and food item pricing in Nigeria. Politely refuse to answer unrelated questions."}
    ]

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
user_input = st.text_input("Ask me anything or send a message")

def is_image_size_allowed(uploaded_file):
    # uploaded_file.size is in bytes, convert to MB
    size_mb = uploaded_file.size / (1024 * 1024)
    return size_mb <= MAX_IMAGE_SIZE_MB

if st.button("Send"):
    if user_input:
        # Add user's message to chat history
        st.session_state.chat.append({"role": "user", "content": user_input})
        
        # Get bot response from OpenAI with full conversation history
        response = ask_openai(st.session_state.chat)
        
        # Append assistant's reply
        st.session_state.chat.append({"role": "assistant", "content": response})

    if uploaded_file:
        if not is_image_size_allowed(uploaded_file):
            st.error(f"Image size exceeds {MAX_IMAGE_SIZE_MB} MB. Please upload a smaller image.")
        else:
            image = Image.open(uploaded_file)
            st.session_state.chat.append({"role": "user", "content": "Image uploaded"})
            response = f"I see an image of size {image.size}"
            st.session_state.chat.append({"role": "assistant", "content": response})

# Display conversation history
for chat in st.session_state.chat:
    if chat["role"] == "user":
        st.markdown(f"**You:** {chat['content']}")
    elif chat["role"] == "assistant":
        st.markdown(f"**Bot:** {chat['content']}")



