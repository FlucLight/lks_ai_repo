import streamlit as st
import joblib
import pandas as pd
import numpy as np

st.set_page_config(page_title="Media Hit Predictor AI", page_icon="🔮", layout="centered")

@st.cache_resource
def load_model():
    return joblib.load('model_prediction_ai_anime.pkl')

model = load_model()

status_labels = {0: "🔴 FLOP (Proyek Gagal/Rugi)", 1: "🟡 AVERAGE (Biasa Aja/Balik Modal)", 2: "🟢 HIT (Sukses Besar/Viral!)"}

st.title("🔮 Media Popularity & Hit Predictor AI")
st.write("Aplikasi cerdas berbasis Machine Learning untuk memprediksi nasib dan kesuksesan proyek media baru.")
st.markdown("---")

st.subheader("📋 Masukkan Spesifikasi Proyek Lu:")

episodes = st.number_input("Jumlah Rencana Episode / Volume", min_value=1, max_value=200, value=12)
experience = st.slider("pengalaman Kreator/Pembuat (Tahun)", 0, 40, 5)
hype_score = st.slider("Estimasi Pre-Release Hype Score", 1.0, 10.0, 5.0, step=0.1)

studio_tier = st.selectbox("Studio Production Tier", ["Tier C", "Tier B", "Tier A", "Tier S"])
budget_level = st.selectbox("Budget Level USD", ["Low", "Medium", "High", "Ultra"])

studio_map = {'Tier C' : 0, 'Tier B' : 1, 'Tier A' : 2, 'Tier S' : 3}
budget_map = {'Low' : 0, 'Medium' : 1, 'High' : 2, 'Ultra' : 3}

st.markdown("---")

if st.button("PREDIKSI NASIB PROYEK", use_container_width=True):

    input_dict = {
        'Studio_Production_Tier' : studio_map[studio_tier],
        'Budget_Level_USD' : budget_map[budget_level],
        'Episodes_Or_Volumes' : episodes,
        'Creator_Experience_Years' : experience,
        'Pre_Release_Hype_Score' : hype_score,
        'Media_Type_Light novel' : 0, 'Media_Type_Manga' : 0, 'Media_Type_Video game' : 0,
        'Primary_Genre_Fantasy' : 0, 'Primary_Genre_Romance' : 0, 'Primary_Genre_Sci-Fi' : 0, 'Primary_Genre_Slice of Life' : 0,
        'Source_Material_Light Novel' : 0, 'Source_Material_Manga' : 0, 'Source_Material_Original' : 0, 'Source_Material_Visual Novel' : 0,
        'Release_Season_Spring' : 0, 'Release_Season_Summer' : 0, 'Release_Season_Winter' : 0 
    }

    df_input = pd.DataFrame([input_dict])

    prediksi_id = model.predict(df_input)[0]
    hasil_akhir = status_labels[prediksi_id]

    st.subheader("Hasil Tebakan AI:")
    if prediksi_id == 2:
        st.success(f"Selamat! {hasil_akhir}")
    elif prediksi_id == 1:
        st.info(f"Rekomendasi Aman: {hasil_akhir}")
    else:
        st.error(f"Peringatan Bahaya: {hasil_akhir}")