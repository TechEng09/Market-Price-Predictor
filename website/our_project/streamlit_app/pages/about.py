import streamlit as st
from forms.contact import contact_form

# --------- PAGE TITLE ---------
st.markdown("""
    <h1 style="text-align: center; color: #2E86C1; font-weight: 900;">
        About Us
    </h1>
""", unsafe_allow_html=True)

# --------- TEAM SECTION WITH COLUMNS ---------
st.markdown("### Meet the Team")
col1, col2, col3 = st.columns(3, gap='large')

with col1:
    st.markdown("### Muhammad-awwal Abdulhammed")
    st.markdown("_Machine Learning Engineer / Backend Developer_")

with col2:
    st.markdown("### Adedayo Wonderment")
    st.markdown("_Data Scientist_")

with col3:
    st.markdown("### Animashaun Jafar")
    st.markdown("_Frontend Developer / Machine Learning Engineer_")

st.write("---")

# --------- FAQ SECTION ---------
st.markdown("""
    <h2 style="color: #2E86C1;">Frequently Asked Questions (FAQ)</h2>
""", unsafe_allow_html=True)

faq_data = {
    "What data is used for predictions?":
        "We use historical market price data from Lagos State collected over the past 5 years.",
    "How accurate are the predictions?":
        "Our model achieves around 85% accuracy based on test data, but real-world results may vary.",
    "Can I use this for any location?":
        "Currently, the model is trained specifically for Nigerian markets only.",
    "How often is the model updated?":
        "We update the model quarterly with the latest data to keep predictions accurate.",
    "How do I interpret the prediction results?":
        "The prediction shows the expected price for the food item on the selected date. Use it to plan purchases accordingly.",
}

for question, answer in faq_data.items():
    with st.expander(question):
        st.write(answer)

st.write("---")

# --------- CONTACT BUTTON & DIALOG ---------

def show_contact_dialog():
    contact_form()

if st.button("Contact Us"):
    show_contact_dialog()


