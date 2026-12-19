
import streamlit as st
st.markdown("""
<style>
.stButton > button p {
    color: black !important;
    font-weight: bold !important;
}
</style>
""", unsafe_allow_html=True)
from datetime import date

st.set_page_config(
    page_title="Ramanujan Magic Square",
    page_icon="✨",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: radial-gradient(
        ellipse at top, #203d65, #071426 75%
    );
    color: #f5d787;
}
[data-testid="stHeader"] {
    background: transparent;
}
h1, h2, h3, p, label {
    color: #f5d787 !important;
}
.stButton > button {
    background: linear-gradient(90deg, #b8860b, #f5d787);
    color: #071426;
    font-weight: bold;
    border: 1px solid gold;
    border-radius: 12px;
    width: 100%;
    padding: 12px;
}
.royal-header {
    text-align: center;
    border: 2px solid #d4af37;
    border-radius: 15px;
    padding: 14px !important;
    background: #08182f;
}
.royal-header .credit-label {
    color: #e9d7a3;
    font-size: 14px;
    margin-top: 8px;
}
.royal-header .credit-name {
    color: #ffffff;
    font-size: clamp(15px, 3.5vw, 19px);
    font-weight: 700;
    line-height: 1.35;
}
.royal-header .event-banner {
    background: transparent;
    color: #f5d787;
    border-radius: 0;
    padding: 0;
    margin-top: 10px;
}
.event-banner .event-title {
    font-size: clamp(20px, 5vw, 29px);
    font-weight: 900;
    color: #f5d787;
    line-height: 1.2;
}
.event-banner .event-date {
    font-size: 15px;
    font-weight: 800;
    margin-top: 4px;
}
.project-heading {
    text-align: center;
    margin: 14px 0 0;
}
.magic-table {
    width: 100%;
    max-width: 440px;
    margin: 20px auto;
    border-spacing: 6px;
    border-collapse: separate;
}
.magic-table td {
    text-align: center;
    font-size: 26px;
    font-weight: bold;
    height: 65px;
    width: 25%;
    border: 2px solid #d4af37;
    border-radius: 8px;
}
.magic-sum {
    text-align: center;
    border: 2px solid #d4af37;
    border-radius: 12px;
    padding: 15px;
    font-size: 28px;
    color: #f5d787;
    background: #0b1c35;
}

.royal-header h1,
.royal-header h2,
.royal-header h3,
.royal-header p {
    margin: 0 !important;
    padding: 3px !important;
    line-height: 1.2 !important;
}

.royal-header hr {
    margin: 5px 0 !important;
}

.royal-header h1 {
    font-size: 24px !important;
}

.royal-header h2 {
    font-size: 22px !important;
}

.royal-header h3 {
    font-size: 16px !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="royal-header">
    <h1>K.T.H.M. COLLEGE</h1>
    <h3>DEPARTMENT OF MATHEMATICS</h3>
    <hr style="border-color:#d4af37;">
    <div class="credit-label">Under the Guidance of</div>
    <div class="credit-name">Prof. Dr. Anjali K. Shinde</div>
    <div class="credit-label">Designed by</div>
    <div class="credit-name">Atharv P. Shelke &amp; Nikhil S. Kamble</div>
    <div class="event-banner">
        <div class="event-title">NATIONAL MATHEMATICS DAY</div>
        <div class="event-date">22 DECEMBER 2026</div>
    </div>
</div>
<div class="project-heading">
    <div style="font-size:35px;">∑ π ∞</div>
    <h2>Ramanujan Magic Square</h2>
    <p>Discover the Magic Hidden in Your Birth Date</p>
</div>
""", unsafe_allow_html=True)

st.write("")
st.subheader("Enter Your Date of Birth")

col1, col2, col3 = st.columns(3)

with col1:
    day = st.number_input("Day", 1, 31, 22)

with col2:
    month = st.number_input("Month", 1, 12, 12)

with col3:
    year = st.number_input("Year", 1000, date.today().year, 2005)

if st.button("Generate Magic Square", type="primary"):

    try:
        dob = date(year, month, day)

        if dob > date.today():
            st.error("Please enter a valid birth date.")

        else:
            a = day
            b = month
            c = year // 100
            d = year % 100

            square = [
                [a, b, c, d],
                [d+1, c-1, b-3, a+3],
                [b-2, a+2, d+2, c-2],
                [c+1, d-1, a+1, b-1]
            ]

            colors = [
                ["#922B35", "#D4AF37", "#D4AF37", "#922B35"],
                ["#176B4D", "#24549A", "#24549A", "#176B4D"],
                ["#176B4D", "#24549A", "#24549A", "#176B4D"],
                ["#922B35", "#D4AF37", "#D4AF37", "#922B35"]
            ]

            st.subheader("Your Personal Magic Square")

            html = '<table class="magic-table">'

            for i in range(4):
                html += "<tr>"

                for j in range(4):
                    bg = colors[i][j]
                    fg = "#071426" if bg == "#D4AF37" else "#FFFFFF"

                    html += (
                        f'<td style="background:{bg};color:{fg};">'
                        f'{square[i][j]}</td>'
                    )

                html += "</tr>"

            html += "</table>"

            st.markdown(html, unsafe_allow_html=True)

            magic_sum = a + b + c + d

            st.markdown(
                f'<div class="magic-sum">MAGIC SUM<br>'
                f'<b>{magic_sum}</b></div>',
                unsafe_allow_html=True
            )

            st.write(
                "Every row, column and main diagonal "
                "has the same sum!"
            )

    except ValueError:
        st.error("Invalid date. Please try again.")

st.markdown("""
<hr style="border-color:#d4af37;">
<div style="text-align:center;color:#f5d787;">
    <p>Celebrating the Legacy of Srinivasa Ramanujan</p>
    <p>Department of Mathematics</p>
    <p>K.T.H.M. College, Nashik</p>
</div>
""", unsafe_allow_html=True)