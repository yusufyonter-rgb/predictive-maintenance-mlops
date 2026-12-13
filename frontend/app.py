import os
import requests
import streamlit as st


API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Predictive Maintenance",
    page_icon="⚙️",
    layout="centered"
)

st.title("⚙️ Predictive Maintenance")
st.subheader("Makine Arıza Tahmin Sistemi")

st.write(
    "Makine çalışma değerlerini girerek arıza riskini tahmin edin."
)

# API durum kontrolü
st.sidebar.header("Sistem Durumu")

try:
    health = requests.get(f"{API_URL}/health", timeout=5)

    if health.status_code == 200:
        health_data = health.json()

        st.sidebar.success("API çalışıyor")
        st.sidebar.write(f"**Model:** {health_data['model']}")
        st.sidebar.write(f"**Alias:** {health_data['alias']}")
        st.sidebar.write(f"**Versiyon:** {health_data['version']}")
    else:
        st.sidebar.error("API yanıt vermiyor")

except requests.exceptions.RequestException:
    st.sidebar.error("API bağlantısı kurulamadı")


# Makine verileri
st.header("Makine Bilgileri")

with st.form("tahmin_formu"):

    makine_tipi = st.selectbox(
        "Makine Tipi",
        ["L", "M", "H"]
    )

    air_temperature = st.number_input(
        "Hava Sıcaklığı (K)",
        min_value=250.1,
        max_value=349.9,
        value=298.1
    )

    process_temperature = st.number_input(
        "İşlem Sıcaklığı (K)",
        min_value=250.1,
        max_value=349.9,
        value=308.6
    )

    rotational_speed = st.number_input(
        "Dönme Hızı (RPM)",
        min_value=1,
        max_value=4999,
        value=1551
    )

    torque = st.number_input(
        "Tork (Nm)",
        min_value=0.0,
        max_value=199.9,
        value=42.8
    )

    tool_wear = st.number_input(
        "Takım Aşınması (dk)",
        min_value=0,
        max_value=499,
        value=0
    )

    submit = st.form_submit_button("Arıza Tahmini Yap")


# Tahmin isteği
if submit:

    veriler = {
        "type": makine_tipi,
        "air_temperature": air_temperature,
        "process_temperature": process_temperature,
        "rotational_speed": rotational_speed,
        "torque": torque,
        "tool_wear": tool_wear
    }

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=veriler,
            timeout=15
        )

        if response.status_code == 200:
            sonuc = response.json()

            st.divider()
            st.header("Tahmin Sonucu")

            if sonuc["ariza_tahmini"] == 1:
                st.error(sonuc["mesaj"])
            else:
                st.success(sonuc["mesaj"])

            olasilik = sonuc["ariza_olasiligi"]

            st.metric(
                "Arıza Olasılığı",
                f"%{olasilik * 100:.2f}"
            )

            st.progress(olasilik)

            st.write(
                f"**Kullanılan model versiyonu:** "
                f"{sonuc['model_versiyonu']}"
            )

            with st.expander("Detaylı JSON Sonucu"):
                st.json(sonuc)

        else:
            st.error(
                f"API hatası: {response.status_code}"
            )
            st.write(response.text)

    except requests.exceptions.RequestException as e:
        st.error(f"API bağlantı hatası: {e}")