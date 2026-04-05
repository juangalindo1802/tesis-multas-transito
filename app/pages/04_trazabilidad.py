import streamlit as st
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
RESULTS_DIR = BASE_DIR / "results"

st.title("Trazabilidad e interpretación")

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

df["zona_id"] = (
    df["lat_grid"].astype(str) + "_" +
    df["lon_grid"].astype(str) + "_" +
    df[col_anio].astype(str) + "_" +
    df[col_mes].astype(str)
)

df = df.sort_values(by="score_riesgo", ascending=False).reset_index(drop=True)

f1, f2, f3 = st.columns(3)

distritos = ["Todos"] + sorted(df["distrito"].dropna().unique().tolist())
anios = ["Todos"] + sorted(df[col_anio].dropna().astype(str).unique().tolist())
niveles = ["Todos"] + sorted(df["nivel_riesgo"].dropna().unique().tolist())

distrito_sel = f1.selectbox("Distrito", distritos)
anio_sel = f2.selectbox("Año", anios)
nivel_sel = f3.selectbox("Nivel de riesgo", niveles)

df_filtrado = df.copy()

if distrito_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["distrito"] == distrito_sel]
if anio_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado[col_anio].astype(str) == anio_sel]
if nivel_sel != "Todos":
    df_filtrado = df_filtrado[df_filtrado["nivel_riesgo"] == nivel_sel]

if df_filtrado.empty:
    st.warning("No hay zonas disponibles para los filtros seleccionados.")
    st.stop()

zona_sel = st.selectbox("Seleccionar zona", df_filtrado["zona_id"].tolist())
fila = df_filtrado[df_filtrado["zona_id"] == zona_sel].iloc[0]

k1, k2, k3, k4 = st.columns(4)
k1.metric("Nivel de riesgo", str(fila["nivel_riesgo"]))
k2.metric("Score de riesgo", round(float(fila["score_riesgo"]), 3))
k3.metric("Distrito", str(fila["distrito"]))
k4.metric("Periodo", f"{int(fila[col_anio])}-{int(fila[col_mes]):02d}")

c1, c2 = st.columns(2)

with c1:
    st.subheader("Ubicación y periodo")
    st.write("Zona ID:", fila["zona_id"])
    st.write("Distrito:", fila["distrito"])
    st.write("Latitud grid:", fila["lat_grid"])
    st.write("Longitud grid:", fila["lon_grid"])
    st.write("Año:", fila[col_anio])
    st.write("Mes:", fila[col_mes])

with c2:
    st.subheader("Variables relevantes")
    st.write("Franja horaria:", fila["franja_horaria"])
    if "cantidad_multas" in fila.index:
        st.write("Cantidad multas:", fila["cantidad_multas"])
    st.write("Score de riesgo:", round(float(fila["score_riesgo"]), 4))
    st.write("Clase:", fila["nivel_riesgo"])

score = float(fila["score_riesgo"])
if score >= 0.75:
    interpretacion = "Zona prioritaria para fiscalización o prevención."
elif score >= 0.40:
    interpretacion = "Zona de riesgo medio que requiere monitoreo."
else:
    interpretacion = "Zona de riesgo bajo en comparación con las demás."

st.info(interpretacion)

atributos = pd.DataFrame({
    "atributo": fila.index.tolist(),
    "valor": fila.values.tolist()
})

st.dataframe(atributos, use_container_width=True)