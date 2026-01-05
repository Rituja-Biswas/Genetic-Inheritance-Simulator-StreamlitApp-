import streamlit as st
from logic import punnett_square, calculate_percentage

st.title("🧬 Mendelian Genetic Inheritance Simulator")

cross = st.selectbox("Select Cross Type", ["Monohybrid", "Dihybrid"])

if cross == "Monohybrid":
    p1 = st.selectbox("Parent 1", ["TT", "Tt", "tt"])
    p2 = st.selectbox("Parent 2", ["TT", "Tt", "tt"])
else:
    p1 = st.selectbox("Parent 1", ["YYRR", "YyRR", "YYRr", "YyRr"])
    p2 = st.selectbox("Parent 2", ["YYRR", "YyRR", "YYRr", "YyRr"])

if st.button("Generate Punnett Square"):
    df = punnett_square(p1, p2)
    percent = calculate_percentage(df)

    st.subheader("Punnett Square")

    # ---- MANUAL TABLE RENDERING (NO DUPLICATE ERROR) ----
    table = "<table border='1' style='border-collapse:collapse;text-align:center;'>"
    table += "<tr><th></th>"
    for col in df.columns:
        table += f"<th>{col}</th>"
    table += "</tr>"

    for idx, row in df.iterrows():
        table += f"<tr><th>{idx}</th>"
        for val in row:
            table += f"<td>{val}</td>"
        table += "</tr>"

    table += "</table>"

    st.markdown(table, unsafe_allow_html=True)

    st.subheader("Inheritance Percentage")
    for k, v in percent.items():
        st.write(f"{k} : {v}%")
