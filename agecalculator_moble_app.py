import streamlit as st
from datetime import datetime
import calendar
st.set_page_config(page_title="Age Calculator", page_icon="🎂", layout="centered")
import streamlit as st

st.set_page_config(page_title="Age Calculator", page_icon="🎂", layout="centered")

hide_elements = """
    <style>
    /* केवल नीचे के Streamlit वॉटरमार्क और बैज को छिपाने के लिए */
    footer {visibility: hidden;}
    [data-testid="stStatusWidget"] {display: none !important;}
    [data-testid="stDecoration"] {display: none !important;}
    div[class*="viewerBadge"] {display: none !important;}
    </style>
"""
st.markdown(hide_elements, unsafe_allow_html=True)

st.title("🎂 Age Calculator")
st.markdown("Apni birthdate daal kar apni sahi umar saal, mahino aur dino me janein.")

birth_date_input = st.date_input(
    "Select Birthdate (Janam Tithi):",
    min_value=datetime(1900, 1, 1),
    max_value=datetime.now()
)

if st.button("Calculate Age 🚀", type="primary"):
    today = datetime.now().date()
    birth_date = birth_date_input
    
    if birth_date > today:
        st.warning("Janam tithi aaj se aage ki nahi ho sakti!")
    else:
        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day

        if days < 0:
            months -= 1
            prev_month = today.month - 1 if today.month > 1 else 12
            prev_year = today.year if today.month > 1 else today.year - 1
            _, days_in_prev_month = calendar.monthrange(prev_year, prev_month)
            days += days_in_prev_month

        if months < 0:
            years -= 1
            months += 12

        st.success(f"🎉 Aapki Umar: *{years} Saal, {months} Mahine, {days} Din* hai!")

# 1. शेयर लिंक का बटन (Calculator के नीचे दिखेगा)
st.write("---")  # हल्की लाइन खींचने के लिए
st.link_button("📲 Share / Copy App Link", "https://age-calculator-shakya.streamlit.app/")

# 2. स्टार रेटिंग (Feedback) का ऑप्शन
st.write("---")
st.subheader("⭐ Rate this App / रेटिंग दें")
rating = st.feedback("stars")

if rating is not None:
    st.success(f"रेटिंग देने के लिए धन्यवाद! आपने हमें {rating + 1} ⭐ दिए।")

st.divider()
st.caption("Created by: Gaurav Shakya Jyonta")
