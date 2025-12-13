import streamlit as st
import requests

# --------- Page Config ---------
st.set_page_config(page_title="Price Prediction", layout="centered")

# --------- API Endpoint ---------
API_URL = "http://127.0.0.1:8000/api/market_price/v1/predict"

# --------- State → Market Mapping ---------
STATE_MARKET_MAP = {
    "adamawa": ["mubi", "madagali", "michika"],
    "borno": [
        "biu", "abba gamaram", "baga road", "bullunkutu", "budum", "custom",
        "kusawam shanu", "maiduguri", "monday", "tashan bama", "damboa",
        "monguno", "gwoza central", "pulka", "bama", "konduga",
        "dikwa central", "mafa", "gamboru", "kashuwan shanu",
        "damassack (cbm)", "banki", "rann", "magumeri central", "ngala"
    ],
    "gombe": ["gombe"],
    "jigawa": ["gujungu"],
    "kaduna": ["giwa", "saminaka"],
    "kano": ["dawanau", "dandume"],
    "katsina": ["kaura namoda"],
    "kebbi": ["gwandu"],
    "lagos": ["lagos"],
    "oyo": ["ibadan"],
    "yobe": [
        "bursari", "damaturu", "damaturu (sunday market)", "geidam",
        "gujba (buni yadi)", "gulani (tettaba)", "jakusko",
        "bade (gashua)", "nguru", "potiskum", "yunusari", "yusufari",
        "machina central", "bayantasha", "shani main market", "damagum"
    ],
    "zamfara": ["aba"],
    "abia": ["aba"]
}

# --------- Commodity List ---------
COMMODITY_LIST = [
    "garri_yellow", "garri_white",
    "rice_local", "rice_imported",
    "yam", "fish",
    "beans_red", "beans_white",
    "meat_beef", "meat_goat"
]

# --------- Header Section ---------
st.markdown("""
    <h1 style="text-align: center; color: #2E86C1; font-weight: 900;">
        🔮 Commodity Price Prediction
    </h1>
    <p style="text-align: center; font-size: 18px; color: #555;">
        Select your state, market and commodity to get predicted prices.
    </p>
    <hr>
""", unsafe_allow_html=True)

# --------- User Selections ---------

state = st.selectbox("Select State", list(STATE_MARKET_MAP.keys()))

# markets filtered by state selection
market = st.selectbox("Select Market", STATE_MARKET_MAP[state])

commodity = st.selectbox("Select Commodity", COMMODITY_LIST)

# --------- Prediction Button ---------
if st.button("Predict Price"):
    payload = {
        "state": state.lower().strip(),
        "market": market.lower().strip(),
        "commodity": commodity.lower().strip()
    }

    with st.spinner("⌛ Fetching estimated price..."):
        try:
            response = requests.post(API_URL, json=payload)

            if response.status_code == 200:
                result = response.json()
                price = result["predicted_price_ngn_per_kg"]

                st.success(f"Predicted Price: ₦{price:,.2f} / kg")

            else:
                st.error("Backend error: Could not get prediction.")
                st.code(response.text)

        except Exception as e:
            st.error("Connection error.")
            st.code(str(e))



