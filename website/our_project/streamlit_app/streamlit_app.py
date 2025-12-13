import streamlit as st
from urllib.parse import parse_qs

# ---------------- Page Config ---------------- #
st.set_page_config(page_title="Market price predictor", layout="wide")

# ---------------- Session State ---------------- #
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# ---------------- Check URL Parameters ---------------- #
query_params = st.experimental_get_query_params()
if "user_id" in query_params and "name" in query_params:
    st.session_state.logged_in = True
    st.session_state.user_name = query_params["name"][0]

# ---------------- Login / Logout Functions ---------------- #
def login():
    if st.button("Log in"):
        st.session_state.logged_in = True
        st.session_state.user_name = "Guest"
        st.rerun()

def logout():
    if st.button("Log out"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.rerun()

# ---------------- Define Pages ---------------- #
login_page = st.Page(login, title="Log in", icon=":material/login:")
logout_page = st.Page(logout, title="Log out", icon=":material/logout:")

home_page = st.Page("pages/home.py", title="Home", icon=":material/home:", default=True)
about_page = st.Page("pages/about.py", title="About", icon=":material/thumb_up:")
chatbot_page = st.Page("pages/chatbot.py", title="Market Assistant", icon=":material/chat:")
prediction_page = st.Page("pages/prediction.py", title="Market Insight Hub", icon=":material/grocery:")
about_app_page = st.Page("pages/about_app.py", title="About the App", icon=":material/info:")
demo_app_page = st.Page("pages/demo.py", title="Demo Page", icon=":material/demography:")

# ---------------- Styling ---------------- #
st.markdown(
    """
    <style>
    .css-1d391kg { margin-bottom: 12px !important; }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- Navigation ---------------- #
if st.session_state.logged_in:
    st.sidebar.markdown(f"**Welcome, {st.session_state.user_name}!**")
    pg = st.navigation([
        home_page,
        prediction_page,
        about_app_page,
        demo_app_page,
        about_page,
        chatbot_page,
        logout_page
    ])
else:
    pg = st.navigation([login_page])

pg.run()
