import streamlit as st
import pandas as pd
import joblib


# ── Konfigurasi Halaman ──────────────────────────────────────────────────────

st.set_page_config(
    page_title="Prediksi Popularitas Skincare",
    page_icon="💄",
    layout="wide",
)

st.title("💄 Prediksi Popularitas Skincare")
st.write("Masukkan data produk skincare untuk memprediksi apakah produk tersebut populer atau tidak.")


# ── Load Model ───────────────────────────────────────────────────────────────

@st.cache_resource
def load_model():
    return joblib.load("models/skincare_model.joblib")


# ── Load Data + Buat Mapping Encoding ────────────────────────────────────────

@st.cache_data
def load_options():
    df = pd.read_csv("data/reviewskincare.csv")
    df["Total_Reviews"] = pd.to_numeric(
        df["Total Reviewers"].str.replace(",", ""), errors="coerce"
    )

    valid_types = [
        "Cream and Lotion",
        "Facial Wash",
        "Make Up Removal",
        "Moisturizer Cream",
        "Moisturizer Gel",
        "Scrub and Expoliation",
        "Sunscreen",
        "Toner",
    ]

    all_brands = sorted(df["Brand"].dropna().str.strip().unique().tolist())

    # Replika LabelEncoder: enumerate(sorted(unique)) → {label: kode}
    type_encoding  = {label: i for i, label in enumerate(sorted(valid_types))}
    brand_encoding = {label: i for i, label in enumerate(all_brands)}

    return valid_types, all_brands, type_encoding, brand_encoding


model                              = load_model()
types, brands, type_enc, brand_enc = load_options()


# ── Form Input ────────

st.subheader("📝 Input Data Produk")

col1, col2 = st.columns(2)

col1.selectbox("Jenis Produk (Type):", options=types,  key="type")
col1.selectbox("Brand:",               options=brands, key="brand")

col2.slider(
    "Rating:",
    min_value=1.0,
    max_value=5.0,
    value=4.0,
    step=0.1,
    key="rating",
)
col2.number_input(
    "Total Reviewers:",
    min_value=1,
    max_value=15000,
    value=500,
    step=1,
    key="total_reviewers",
)


# ── Tombol Prediksi ──────────────────────────────────────────────────────────

if st.button("🔮 Prediksi Sekarang", use_container_width=True):
    input_data = pd.DataFrame([{
        "Type":          type_enc[st.session_state.type],
        "Brand":         brand_enc[st.session_state.brand],
        "Rating":        st.session_state.rating,
        "Total_Reviews": st.session_state.total_reviewers,
    }])

    prediction = model.predict(input_data)[0]

    st.divider()

    if prediction == 1:
        st.success("🔥 Produk diprediksi **POPULER**")
    else:
        st.error("❌ Produk diprediksi **TIDAK populer**")

    st.info("ℹ️ Hasil ini adalah estimasi berdasarkan model Machine Learning Random Forest, bukan angka pasti.")