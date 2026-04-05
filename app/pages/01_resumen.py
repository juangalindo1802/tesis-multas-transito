import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = BASE_DIR / "results"

st.title("Resumen del sistema predictivo")

modo = st.radio(
    "Modo",
    ["Histórico", "Validación", "Predicción futura"],
    horizontal=True
)

if modo == "Histórico":
    pred = pd.read_csv(RESULTS_DIR / "historico_zonas.csv")
    top = pred.sort_values(
        ["score_riesgo", "cantidad_multas"],
        ascending=[False, False]
    ).head(50)
elif modo == "Validación":
    pred = pd.read_csv(RESULTS_DIR / "predicciones_zonas_validacion.csv")
    top = pd.read_csv(RESULTS_DIR / "top_zonas_riesgo_validacion.csv")
else:
    pred = pd.read_csv(RESULTS_DIR / "predicciones_zonas_futuro.csv")
    top = pd.read_csv(RESULTS_DIR / "top_zonas_riesgo_futuro.csv")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total registros", len(pred))
col2.metric("Distritos", pred["distrito"].nunique())
col3.metric("Alta incidencia", (pred["nivel_riesgo"] == "Alta incidencia").sum())
col4.metric("Score promedio", round(pred["score_riesgo"].mean(), 3))

st.subheader("Vista previa")
st.dataframe(pred.head(20), use_container_width=True)

if modo != "Histórico":
    metricas_path = RESULTS_DIR / "metricas_modelos_o3_t1.csv"
    if metricas_path.exists():
        metricas = pd.read_csv(metricas_path)
        st.subheader("Métricas del modelo")
        st.dataframe(metricas, use_container_width=True)

st.subheader("Top zonas priorizadas")
st.dataframe(top.head(20), use_container_width=True)