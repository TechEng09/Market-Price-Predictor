import streamlit as st
from PIL import Image

# ---------------------------
# HEADER
# ---------------------------
st.markdown("""
    <h1 style="text-align: center; color: #2E86C1; font-weight: 900; letter-spacing: 1px;">
        SMART MARKET PREDICTOR
    </h1>
    <h3 style="text-align: center; color: #555;">
        Your AI-Powered Food Market Assistant
    </h3>
""", unsafe_allow_html=True)

st.markdown("""
### Overview
The **Smart Market Predictor** helps users understand and predict food item prices in local markets using AI.
Whether you're a shopper, vendor, or researcher, the app provides clear and reliable insights based on real
market data.  
You can upload item images, explore trends, or ask intelligent questions to make smarter market decisions.
""")

# ---------------------------
# IMAGES + DESCRIPTION (NO COLUMNS)
# ---------------------------
image1 = Image.open("pages/image1.jpg")
image2 = Image.open("pages/image2.jpg")

# Section 1 – Image + Text
st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
st.image(image1, width=350)
st.markdown("""
#### 💡 Smart Price Prediction
Get accurate AI-generated price forecasts by uploading an image or typing the food item on the chatbot  
Our system analyzes current market prices, seasonality, and demand patterns to give you the best estimate.  
Whether you're a vendor setting prices or a buyer planning purchases, this tool saves you time and money.
""")
st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

# Section 2 – Image + Text
st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
st.image(image2, width=350)
st.markdown("""
#### 📈 Market Trends & Insights
Access easy-to-understand charts and analytics that reveal how prices fluctuate over time.  
See demand surges, seasonal effects, and supply changes in your local markets.  
This helps both sellers and buyers anticipate changes and make smarter decisions.
""")
st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("""
### 🚀 Built for the Lagos Impact Hackathon  
<small>Empowering communities with real-time, AI-driven market intelligence.</small>
""", unsafe_allow_html=True)

