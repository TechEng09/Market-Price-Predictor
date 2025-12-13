import streamlit as st

st.markdown("""
    <h1 style="text-align: center; color: #2E86C1; font-weight: 900;">
        About AI Market Predictor
    </h1>
""", unsafe_allow_html=True)

st.markdown("""
## What We Do
Welcome to **AI Market Predictor**, your trusted assistant for forecasting prices of key food items in Lagos State markets.  
Our mission is to empower traders and buyers with accurate, data-driven insights so you can make smarter and more profitable decisions.
""")

st.markdown("""
## How It Works
We leverage historical market price data and advanced machine learning models to uncover patterns and predict future prices.  
This enables you to plan your purchases and sales confidently while minimizing risks.
""")

st.markdown("""
## Key Features
- 🚀 Fast and accurate price predictions  
- 🎯 User-friendly interface designed for simplicity  
- 🔄 Regular updates to improve prediction accuracy  
- 💡 Practical insights to help you make informed food-buying decisions
""")

st.markdown("""
## Why It Matters
Understanding future price trends helps you:  
- 💰 Save money by purchasing at the optimal time  
- 📈 Maximize profits by selling strategically  
- 🧠 Stay informed on market dynamics without relying on guesswork
""")

if st.button("Show a Market Tip 💡"):
    st.info("Did you know? Prices tend to rise during the rainy season due to transportation challenges. Plan your purchases ahead!")

st.markdown("---")

st.markdown("""
<div style="text-align: center; font-size: 0.9em; color: #888;">
    © 2024 AI Market Predictor — Empowering Lagos markets with AI-driven insights.
</div>
""", unsafe_allow_html=True)


