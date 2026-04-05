import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = BASE_DIR / "results"

st.title("Tabla de resultados y filtros")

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
    df = pd.read_csv(RESULTS_DIR / "predicciones_zonas_validacion.csv")
    col_anio = "anio_pred"
    col_mes = "mes_pred"
else:
    df = pd.read_csv(RESULTS_DIR / "predicciones_zonas_futuro.csv")
    col_anio = "anio_pred"
    col_mes = "mes_pred"

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total registros", len(df))
col2.metric("Distritos", df["distrito"].nunique())
col3.metric("Alta incidencia", (df["nivel_riesgo"] == "Alta incidencia").sum())
col4.metric("Score promedio", round(df["score_riesgo"].mean(), 3))

st.divider()

f1, f2, f3, f4 = st.columns(4)

distritos = ["Todos"] + sorted(df["distrito"].dropna().unique().tolist())
niveles = ["Todos"] + sorted(df["nivel_riesgo"].dropna().unique().tolist())
anios = ["Todos"] + sorted(df[col_anio].dropna().astype(str).unique().tolist())
meses = ["Todos"] + sorted(df[col_mes].dropna().astype(str).unique().tolist())

distrito_sel = f1.selectbox("Distrito", distritos)
nivel_sel = f2.selectbox("Nivel de riesgo", niveles)
anio_sel = f3.selectbox("Año", anios)
mes_sel = f4.selectbox("Mes", meses)

f5, f6 = st.columns(2)

franjas = ["Todos"] + sorted(df["franja_horaria"].dropna().astype(str).unique().tolist())
franja_sel = f5.selectbox("Franja horaria", franjas)

score_min = float(df["score_riesgo"].min())
score_max = float(df["score_riesgo"].max())

score_range = f6.slider(
    "Rango de score de riesgo",
    min_value=round(score_min, 3),
    max_value=round(score_max, 3),
    value=(round(score_min, 3), round(score_max, 3)),
    step=0.001
)

df_filtrado = df.copy()

if distrito_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["distrito"] == distrito_sel]
if nivel_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nivel_riesgo"] == nivel_sel]
if anio_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado[col_anio].astype(str) == anio_sel]
if mes_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado[col_mes].astype(str) == mes_sel]
if franja_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["franja_horaria"].astype(str) == franja_sel]

df_filtrado = df_filtrado[
    (df_filtrado["score_riesgo"] >= score_range[0]) &
    (df_filtrado["score_riesgo"] <= score_range[1])
]

if "cantidad_multas" in df_filtrado.columns:
    df_filtrado = df_filtrado.sort_values(
        ["score_riesgo", "cantidad_multas"],
        ascending=[False, False]
    )
else:
    df_filtrado = df_filtrado.sort_values(
        ["score_riesgo"],
        ascending=[False]
    )

st.subheader("Resultados filtrados")
st.dataframe(df_filtrado, use_container_width=True, height=500)

csv = df_filtrado.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Descargar resultados filtrados CSV",
    data=csv,
    file_name="resultados_filtrados.csv",
    mime="text/csv"
)