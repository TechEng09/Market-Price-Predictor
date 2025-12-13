import streamlit as st
from PIL import Image

st.set_page_config(page_title="AI Market Predictor", layout="wide")

# --- Load images ---
image1 = Image.open("pages/image1.jpg")
image2 = Image.open("pages/image2.jpg")

# --- Small CSS for spacing only ---
st.markdown("""
    <style>
        .hero-title {
            font-size: 40px;
            font-weight: 800;
        }
        .hero-sub {
            font-size: 18px;
            color: #444;
        }
    </style>
""", unsafe_allow_html=True)

# -----------------------
# HERO SECTION
# -----------------------
st.markdown("<p class='hero-title'>AI Market Predictor</p>", unsafe_allow_html=True)
st.markdown("<p class='hero-sub'>Predict food prices. Explore market insights. Make smarter decisions.</p>", unsafe_allow_html=True)

st.write("")
colA, colB = st.columns(2)
with colA:
    st.button("🔮 Start Prediction")
with colB:
    st.button("📊 View Data Insights")

st.write("---")

# -----------------------
# FEATURE CARDS (NO HTML)
# -----------------------

st.subheader("App Features")

col1, col2 = st.columns(2)

with col1:
    with st.container():
        st.image(image1, use_container_width=True)
        st.subheader("💡 Smart Price Prediction")
        st.write(
            "Upload an image or enter item details to get accurate AI-powered price forecasts "
            "for common food items in the Nigerian market."
        )

with col2:
    with st.container():
        st.image(image2, use_container_width=True)
        st.subheader("📈 Market Trends & Insights")
        st.write(
            "View charts and analytics showing price movements, demand trends, and market patterns "
            "to help buyers and sellers stay ahead."
        )

st.write("---")

# -----------------------
# FOOTER SECTION
# -----------------------
st.write("### 🚀 Built for the Lagos Impact Hackathon")
st.caption("Empowering local communities with AI-driven market intelligence.")


