from datetime import date
import streamlit as st

st.set_page_config(page_title="Ramanujan Magic Square", page_icon="✨", layout="centered")

st.markdown("""
<style>
.stApp{background:linear-gradient(120deg,#ffe0ef,#fff4c8,#c8f5f5);color:#39236d}
[data-testid="stHeader"]{background:transparent}
.block-container{max-width:850px;padding:3.8rem 1.2rem 2rem}
.festival,.hero,.magic-sum{text-align:center;border-radius:24px;box-shadow:0 8px 24px #7553a222}
.festival{background:linear-gradient(110deg,#ffcce5,#fff0ad,#b6eef4);border:2px solid white;padding:16px 12px;color:#39236d}
.college{font-size:clamp(20px,4vw,28px);font-weight:850}
.department{font-size:14px;letter-spacing:1px;font-weight:600}
.credits{border-top:1px solid #b77fc3;max-width:590px;margin:9px auto 0;padding-top:7px;display:flex;flex-wrap:wrap;justify-content:center;gap:6px 28px}
.credits small{display:block;font-size:12px}
.credits b{font-size:clamp(14px,3.5vw,16px)}
.event{color:#a51b68;font-size:clamp(19px,4vw,27px);font-weight:900;margin-top:9px;line-height:1.25}
.hero{background:linear-gradient(115deg,#7435d0,#ba247c,#a64a19);color:white;padding:16px 10px;margin-top:15px}
.hero h1{font-size:clamp(26px,5vw,40px);color:white!important;line-height:1.16;padding:5px 0 7px!important;letter-spacing:-.7px}
.hero .stars{font-size:21px;color:#ffe896;letter-spacing:5px}
.prompt{text-align:center;font-size:20px;font-weight:750;margin-top:16px;color:#39236d}
[data-testid="stNumberInput"] label p{color:#39236d!important;font-weight:700}
[data-testid="stNumberInput"] [data-baseweb="input"]{border-radius:14px;border:1px solid #bda1df;background:white}
[data-testid="stNumberInput"] input,[data-testid="stNumberInput"] button{color:#39236d!important;background:#fff!important;-webkit-text-fill-color:#39236d}
[data-testid="stNumberInput"] input{font-weight:700;font-size:17px}
.stButton button{width:100%;background:#6534bd!important;border:0;border-radius:30px;min-height:48px;box-shadow:0 5px 14px #52209130;transition:transform .15s}
.stButton button p{color:white!important;font-weight:750!important}
.stButton button:hover{transform:translateY(-2px);background:#5123a5!important}
.magic-table{margin:0 auto;width:100%;max-width:430px;border-spacing:6px!important;border-collapse:separate!important;border:0!important;table-layout:fixed}
.magic-table td{height:clamp(48px,10vw,65px);font-size:25px;font-weight:bold;text-align:center;border:0!important;border-radius:14px;padding:3px!important;box-shadow:0 4px 8px #4e317b22}
.magic-sum{background:#ffffffce;border:2px solid white;margin:auto;max-width:420px;padding:10px;color:#6534bd;font-weight:700;letter-spacing:2px}
.magic-sum b{font-size:32px;line-height:1.2;color:#a51b68}
.caption,.end{text-align:center;color:#39236d;font-size:15px}
.end{border-top:1px solid #b77fc3;padding:14px 0;margin-top:7px;font-size:13px}
[data-testid="stAlert"]{background:#fff1f3;color:#8a1940}
@media(max-width:640px){
.block-container{padding:3.5rem .85rem 1rem}
.festival{padding:12px 5px}.department{font-size:12px}
[data-testid="stHorizontalBlock"]{flex-wrap:nowrap!important;gap:6px}
[data-testid="stHorizontalBlock"]>div{flex:1 1 0!important;min-width:0!important}
[data-testid="stNumberInput"] button{width:23px!important;min-width:20px!important;padding:0!important}
[data-testid="stNumberInput"] input{padding:5px!important;font-size:16px}
}
@media(max-width:365px){[data-testid="stNumberInput"] button{display:none}}
</style>
<div class="festival">
<div class="college">KTHM COLLEGE, NASHIK</div>
<div class="department">DEPARTMENT OF MATHEMATICS</div>
<div class="credits">
<div><small>Under the Guidance of</small><b>Prof. Dr. Anjali K. Shinde</b></div>
<div><small>Designed by</small><b>Atharv P. Shelke &amp; Nikhil S. Kamble</b></div>
</div>
<div class="event">NATIONAL MATHEMATICS DAY</div>
<b>22 DECEMBER 2026</b>
</div>
<div class="hero">
<div class="stars" aria-hidden="true">✦ ∑ π ∞ ✦</div>
<h1>Ramanujan Magic Square</h1>
<div>Discover the magic hidden in your birth date</div>
</div>
<div class="prompt">Enter your date of birth</div>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    day = st.number_input("Day", 1, 31, 22)

with col2:
    month = st.number_input("Month", 1, 12, 12)

with col3:
    year = st.number_input("Year", 1000, date.today().year, 2005)

if st.button("Generate Magic Square", type="primary", use_container_width=True):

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


            st.markdown('<div class="prompt">Birthday Magic Square</div>', unsafe_allow_html=True)
            colors = ["#7139c9", "#bd2877", "#087170", "#a64a19"]
            rows = []
            for i, row in enumerate(square):
                cells = []
                for j, value in enumerate(row):
                    color = colors[2 * (i in (1, 2)) + (j in (1, 2))]
                    cells.append(f'<td style="background:{color};color:white">{value}</td>')
                rows.append("<tr>" + "".join(cells) + "</tr>")
            st.markdown('<table class="magic-table" aria-label="Magic square"><tbody>' +
                        "".join(rows) + "</tbody></table>", unsafe_allow_html=True)
            magic_sum = a + b + c + d
            st.markdown(f'<div class="magic-sum">MAGIC SUM<br><b>{magic_sum}</b></div>',
                        unsafe_allow_html=True)
            st.markdown('<div class="caption">The numbers in each row, each column, each main diagonal and each group of four boxes of the same colour add up to the same number (the magic sum).</div>',
                        unsafe_allow_html=True)
    except ValueError:
        st.error("Invalid date. Please try again.")

st.markdown("""
<div class="end"><b>Celebrating the Legacy of Srinivasa Ramanujan</b><br>
Department of Mathematics · K.T.H.M. College, Nashik</div>
""", unsafe_allow_html=True)
