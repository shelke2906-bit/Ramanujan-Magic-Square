
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Ramanujan Magic Square",
    page_icon="🔢"
)

st.title("Ramanujan Magic Square Generator")
st.write("Enter your date of birth")

day = int(st.number_input("Day", 1, 31, 29))
month = int(st.number_input("Month", 1, 12, 6))
year = int(st.number_input("Year", 1, 9999, 2005))

if st.button("Generate Magic Square"):

    try:
        dob = date(year, month, day)
    except ValueError as error:
        st.error(str(error))
        st.stop()

    if dob > date.today():
        st.error("Birth date cannot be in the future.")
        st.stop()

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
        ["red", "yellow", "yellow", "red"],
        ["green", "blue", "blue", "green"],
        ["green", "blue", "blue", "green"],
        ["red", "yellow", "yellow", "red"]
    ]

    html = '<table style="width:100%; border-collapse:collapse; text-align:center;">'

    for i in range(4):
        html += "<tr>"

        for j in range(4):
            color = colors[i][j]
            text = "black" if color == "yellow" else "white"

            html += f'<td style="background-color:{color}; color:{text}; border:2px solid black; padding:20px; font-size:25px;">{square[i][j]}</td>'

        html += "</tr>"

    html += "</table>"

    st.subheader("Your Magic Square")
    st.markdown(html, unsafe_allow_html=True)
    st.success(f"Magic Sum = {sum(square[0])}")
