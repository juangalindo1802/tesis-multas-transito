import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = BASE_DIR / "results"

st.title("Mapa interactivo de zonas de riesgo")

modo = st.radio(
    "Modo",
    ["Histórico", "Validación", "Predicción futura"],
    horizontal=True
)

if modo == "Histórico":
    df = pd.read_csv(RESULTS_DIR / "historico_zonas.csv")
    col_anio = "anio"
    col_mes = "mes"
elif modo == "Validación":
    df = pd.read_csv(RESULTS_DIR / "zonas_riesgo_mapa_validacion.csv")
    col_anio = "anio_pred"
    col_mes = "mes_pred"
else:
    df = pd.read_csv(RESULTS_DIR / "zonas_riesgo_mapa_futuro.csv")
    col_anio = "anio_pred"
    col_mes = "mes_pred"

col1, col2, col3 = st.columns(3)

distritos = ["Todos"] + sorted(df["distrito"].dropna().unique().tolist())
anios = ["Todos"] + sorted(df[col_anio].dropna().astype(str).unique().tolist())
meses = ["Todos"] + sorted(df[col_mes].dropna().astype(str).unique().tolist())

distrito_sel = col1.selectbox("Distrito", distritos)
anio_sel = col2.selectbox("Año", anios)
mes_sel = col3.selectbox("Mes", meses)

if distrito_sel != "Todos":
    df = df[df["distrito"] == distrito_sel].copy()
if anio_sel != "Todos":
    df = df[df[col_anio].astype(str) == anio_sel].copy()
if mes_sel != "Todos":
    df = df[df[col_mes].astype(str) == mes_sel].copy()

if df.empty:
    st.warning("No hay datos para los filtros seleccionados.")
    st.stop()

zonas = (
    df.groupby(["lat_grid", "lon_grid", "distrito"], as_index=False)
    .agg(
        score_riesgo=("score_riesgo", "mean"),
        total_registros=("score_riesgo", "size")
    )
)

centro_lat = zonas["lat_grid"].mean()
centro_lon = zonas["lon_grid"].mean()

tipo_mapa = st.radio(
    "Tipo de visualización",
    ["Zonas agregadas", "Hotspot visual"],
    horizontal=True
)

if tipo_mapa == "Zonas agregadas":
    fig = px.scatter_map(
        zonas,
        lat="lat_grid",
        lon="lon_grid",
        color="score_riesgo",
        size="total_registros",
        hover_name="distrito",
        hover_data={
            "lat_grid": True,
            "lon_grid": True,
            "score_riesgo": ':.3f',
            "total_registros": True
        },
        zoom=11,
        center={"lat": centro_lat, "lon": centro_lon},
        height=700,
        title=f"Zonas agregadas - {modo}"
    )
else:
    fig = px.scatter_map(
        zonas,
        lat="lat_grid",
        lon="lon_grid",
        color="score_riesgo",
        size="total_registros",
        hover_name="distrito",
        hover_data={
            "lat_grid": True,
            "lon_grid": True,
            "score_riesgo": ':.3f',
            "total_registros": True
        },
        zoom=11,
        center={"lat": centro_lat, "lon": centro_lon},
        height=700,
        title=f"Mapa de intensidad - {modo}",
        color_continuous_scale="YlOrRd"
    )

st.plotly_chart(fig, use_container_width=True)
st.dataframe(
    zonas.sort_values(["score_riesgo", "total_registros"], ascending=[False, False]),
    use_container_width=True
)