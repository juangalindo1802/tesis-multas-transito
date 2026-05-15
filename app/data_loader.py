import pandas as pd
import streamlit as st


@st.cache_data
def cargar_csv(ruta):
    if not ruta.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(ruta)
    except Exception as e:
        st.error(f"No se pudo leer el archivo: {ruta}")
        st.exception(e)
        return pd.DataFrame()


def normalizar_columnas(df):
    if df.empty:
        return df

    df = df.copy()

    columnas_fecha = [
        "fecha_modelo",
        "fecha_inicio_semana",
        "fecha_fin_semana"
    ]

    for col in columnas_fecha:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")

    columnas_prob = [
        "proba_alta",
        "prob_alta_promedio",
        "prob_alta_maxima"
    ]

    for col in columnas_prob:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    columnas_coord = [
        "lat_centro",
        "lon_centro",
        "latitud",
        "longitud"
    ]

    for col in columnas_coord:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


def cargar_datos(
    archivo_diario,
    archivo_semanal,
    archivo_ranking_diario,
    archivo_ranking_semanal,
    archivo_mapa_diario,
    archivo_mapa_semanal
):
    df_diario = normalizar_columnas(cargar_csv(archivo_diario))
    df_semanal = normalizar_columnas(cargar_csv(archivo_semanal))

    ranking_diario = normalizar_columnas(cargar_csv(archivo_ranking_diario))
    ranking_semanal = normalizar_columnas(cargar_csv(archivo_ranking_semanal))

    mapa_diario = normalizar_columnas(cargar_csv(archivo_mapa_diario))
    mapa_semanal = normalizar_columnas(cargar_csv(archivo_mapa_semanal))

    return {
        "diario": df_diario,
        "semanal": df_semanal,
        "ranking_diario": ranking_diario,
        "ranking_semanal": ranking_semanal,
        "mapa_diario": mapa_diario,
        "mapa_semanal": mapa_semanal,
    }


def validar_datos(datos):
    faltantes = []

    if datos["diario"].empty:
        faltantes.append("Predicciones diarias futuras")

    if datos["semanal"].empty:
        faltantes.append("Predicciones semanales futuras")

    return faltantes