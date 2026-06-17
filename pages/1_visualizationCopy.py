import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ── Konfigurasi Halaman ──────────────────────────────────────────────────────

st.set_page_config(
    page_title="Visualisasi Data Skincare",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Visualisasi Data Skincare")
st.write("Halaman ini menampilkan berbagai visualisasi dari dataset skincare.")


# ── Load Data ────────────────────────────────────────────────────────────────

@st.cache_data
def load_data():
    df = pd.read_csv("data/reviewskincare.csv")
    # Bersihkan kolom Total Reviewers (hapus koma, konversi ke angka)
    df["Total Reviewers"] = pd.to_numeric(
        df["Total Reviewers"].str.replace(",", ""), errors="coerce"
    )
    # Hapus outlier rating di atas 5
    df = df[df["Rating"] <= 5].dropna(subset=["Rating", "Total Reviewers"])
    return df


df = load_data()


# ── Sidebar Filter ───────────────────────────────────────────────────────────

st.sidebar.header("🔍 Filter Data")

types = ["Semua"] + sorted(df["Type"].dropna().unique().tolist())
selected_type = st.sidebar.selectbox("Kategori Produk", types)

min_rating, max_rating = st.sidebar.slider(
    "Rentang Rating",
    min_value=1.0,
    max_value=5.0,
    value=(1.0, 5.0),
    step=0.1,
)

# Terapkan filter
filtered_df = df.copy()
if selected_type != "Semua":
    filtered_df = filtered_df[filtered_df["Type"] == selected_type]
filtered_df = filtered_df[
    (filtered_df["Rating"] >= min_rating) & (filtered_df["Rating"] <= max_rating)
]

st.caption(f"Menampilkan **{len(filtered_df):,}** produk dari total **{len(df):,}** produk.")


# ── Visualisasi ──────────────────────────────────────────────────────────────

st.subheader("📈 Distribusi Data")

col1, col2 = st.columns(2)

with col1:
    st.write("**Distribusi Rating Produk**")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(filtered_df["Rating"], bins=20, color="steelblue", edgecolor="white")
    ax.set_xlabel("Rating")
    ax.set_ylabel("Jumlah Produk")
    ax.set_title("Distribusi Rating")
    st.pyplot(fig)
    plt.close(fig)

with col2:
    st.write("**Jumlah Produk per Kategori**")
    fig, ax = plt.subplots(figsize=(6, 4))
    type_counts = filtered_df["Type"].value_counts().head(8)
    sns.barplot(x=type_counts.values, y=type_counts.index, ax=ax, color="coral")
    ax.set_xlabel("Jumlah Produk")
    ax.set_ylabel("Kategori")
    ax.set_title("Top 8 Kategori Produk")
    st.pyplot(fig)
    plt.close(fig)

st.divider()

col3, col4 = st.columns(2)

with col3:
    st.write("**Top 10 Brand Terbanyak**")
    fig, ax = plt.subplots(figsize=(6, 4))
    brand_counts = filtered_df["Brand"].value_counts().head(10)
    sns.barplot(x=brand_counts.values, y=brand_counts.index, ax=ax, color="mediumpurple")
    ax.set_xlabel("Jumlah Produk")
    ax.set_ylabel("Brand")
    ax.set_title("Top 10 Brand")
    st.pyplot(fig)
    plt.close(fig)

with col4:
    st.write("**Rating vs Total Reviewers**")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.scatter(
        filtered_df["Rating"],
        filtered_df["Total Reviewers"],
        alpha=0.4,
        color="teal",
        edgecolors="none",
        s=20,
    )
    ax.set_xlabel("Rating")
    ax.set_ylabel("Total Reviewers")
    ax.set_title("Rating vs Popularitas")
    st.pyplot(fig)
    plt.close(fig)


# ── Tampilkan Dataframe ──────────────────────────────────────────────────────

st.subheader("📄 Data Hasil Filter")
st.dataframe(
    filtered_df[["Type", "Name", "Brand", "Rating", "Total Reviewers"]],
    use_container_width=True,
)