import streamlit as st, requests, pandas as pd

API = "http://127.0.0.1:8000"
st.title("Water Potability Checker")
tab1, tab2 = st.tabs(["Check water", "History"])

with tab1:
    village = st.text_input("Village name")
    c1, c2, c3 = st.columns(3)
    ph = c1.number_input("pH", 0.0, 14.0, 7.0)
    hardness = c2.number_input("Hardness", value=150.0)
    solids = c3.number_input("Solids", value=20000.0)
    chloramines = c1.number_input("Chloramines", value=7.0)
    sulfate = c2.number_input("Sulfate", value=330.0)
    conductivity = c3.number_input("Conductivity", value=400.0)
    organic_carbon = c1.number_input("Organic carbon", value=14.0)
    trihalomethanes = c2.number_input("Trihalomethanes", value=66.0)
    turbidity = c3.number_input("Turbidity", value=4.0)

    if st.button("Check water"):
        payload = dict(village=village, ph=ph, hardness=hardness, solids=solids,
                       chloramines=chloramines, sulfate=sulfate, conductivity=conductivity,
                       organic_carbon=organic_carbon, trihalomethanes=trihalomethanes,
                       turbidity=turbidity)
        r = requests.post(f"{API}/predict", json=payload)
        if r.ok:
            res = r.json()
            (st.success if res["potable"] else st.error)(
                f"{'Likely safe' if res['potable'] else 'Likely unsafe'} "
                f"(probability {res['probability']:.0%})")
        else:
            st.warning(r.text)

with tab2:
    data = requests.get(f"{API}/history").json()
    if data:
        st.dataframe(pd.DataFrame(data))