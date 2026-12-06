import streamlit as st
import pandas as pd
import joblib

# Modeli yükle
model = joblib.load("random_forest_model.pkl")

# Sayfa ayarları
st.set_page_config(
    page_title="İkinci El Araç Fiyat Tahmini",
    page_icon="🚗",
    layout="centered"
)

st.title("🚗 İkinci El Araç Fiyat Tahmini")
st.write("Random Forest modeli ile ikinci el araç satış fiyatını tahmin edin.")

st.divider()

st.subheader("Araç Bilgileri")

# Kullanıcı girdileri
year = st.number_input(
    "Araç Model Yılı",
    min_value=1990,
    max_value=2026,
    value=2015,
    step=1
)

km_driven = st.number_input(
    "Kilometre",
    min_value=0,
    max_value=1000000,
    value=50000,
    step=1000
)

transmission = st.selectbox(
    "Vites Türü",
    options=["Manual", "Automatic"]
)

owner = st.selectbox(
    "Araç Sahipliği",
    options=[
        "First Owner",
        "Second Owner",
        "Third Owner",
        "Fourth & Above Owner",
        "Test Drive Car"
    ]
)

# Kategorik değerleri sayısala dönüştür
transmission_value = {
    "Manual": 0,
    "Automatic": 1
}[transmission]

owner_value = {
    "First Owner": 1,
    "Second Owner": 2,
    "Third Owner": 3,
    "Fourth & Above Owner": 4,
    "Test Drive Car": 0
}[owner]

# Tahmin butonu
if st.button("Fiyatı Tahmin Et", type="primary"):

    input_data = pd.DataFrame({
        "transmission": [transmission_value],
        "year": [year],
        "owner": [owner_value],
        "km_driven": [km_driven]
    })

    prediction = model.predict(input_data)[0]

    st.success("Tahmin tamamlandı!")

    st.subheader("Tahmini Araç Satış Fiyatı")
    st.markdown(f"## {prediction:,.0f} ₹")

    st.caption("Bu değer makine öğrenmesi modelinin tahminidir; gerçek satış fiyatı farklı olabilir.")