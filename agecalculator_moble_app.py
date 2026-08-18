import streamlit as st
from datetime import datetime
import calendar

st.set_page_config(
    page_title="Age Calculator - Sahi Umar Janein",
    page_icon="🎂",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Google Search Engine Optimization (SEO) के लिए Meta Tags
st.markdown("""
    <head>
        <meta name="description" content="Age Calculator App: Apni birthdate daal kar apni sahi umar saal, mahino aur dino mein jaanein. Simple and fast age calculator.">
        <meta name="keywords" content="Age Calculator, Age Calculator Online, Umar Kaise Nikale, Age Calculator Shakya">
        <meta name="author" content="Gaurav Shakya">
    </head>
""", unsafe_allow_html=True)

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
       
st.write("---")
share_html = """
    <div style="text-align: center; margin-top: 10px;">
        <button onclick="shareApp()" style="
            background-color: #ff4b4b; 
            color: white; 
            border: none; 
            padding: 10px 20px; 
            font-size: 16px; 
            border-radius: 8px; 
            cursor: pointer;
            width: 100%;
            font-weight: bold;">
            📲 Share / Copy App Link
        </button>
    </div>

    <script>
    function shareApp() {
        const shareData = {
            title: 'Age Calculator',
            text: 'Apni birthdate daal kar apni sahi umar jaanein!',
            url: 'https://agecalculatorshakya.streamlit.app/'
        };
        if (navigator.share) {
            navigator.share(shareData);
        } else {
            navigator.clipboard.writeText(shareData.url);
            alert("Link copied to clipboard!");
        }
    }
    </script>
"""
st.components.v1.html(share_html, height=70)

st.divider()
st.caption("Created by: Gaurav Shakya Jyonta")
