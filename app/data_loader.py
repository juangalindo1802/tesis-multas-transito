import pandas as pd
import streamlit as st

from config import (
    PRED_DIARIO_FILE,
    PRED_SEMANAL_FILE,
    RANKING_DIARIO_FILE,
    RANKING_SEMANAL_FILE,
    MAPA_DIARIO_FILE,
    MAPA_SEMANAL_FILE,
)


@st.cache_data
def load_csv(path):
    """
    Carga un archivo CSV de forma segura.
    Si el archivo no existe o no puede leerse, devuelve un DataFrame vacío.
    """
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        st.error(f"No se encontró el archivo: {path}")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"Error al leer el archivo {path}: {e}")
        return pd.DataFrame()


@st.cache_data
def load_all_data():
    """
    Carga todos los archivos generados en RE 3.3.
    """
    data = {
        "pred_diario": load_csv(PRED_DIARIO_FILE),
        "pred_semanal": load_csv(PRED_SEMANAL_FILE),
        "ranking_diario": load_csv(RANKING_DIARIO_FILE),
        "ranking_semanal": load_csv(RANKING_SEMANAL_FILE),
        "mapa_diario": load_csv(MAPA_DIARIO_FILE),
        "mapa_semanal": load_csv(MAPA_SEMANAL_FILE),
    }

    return data


def prepare_dataframe(df):
    """
    Estandariza algunos campos para evitar errores en filtros y visualización.
    """
    if df.empty:
        return df

    df = df.copy()

    if "fecha_modelo" in df.columns:
        df["fecha_modelo"] = pd.to_datetime(df["fecha_modelo"], errors="coerce")

    if "distrito_recuperado" in df.columns:
        df["distrito_recuperado"] = df["distrito_recuperado"].fillna("SIN_DISTRITO_RECUPERADO")

    if "via_recuperada" in df.columns:
        df["via_recuperada"] = df["via_recuperada"].fillna("SIN_VIA_RECUPERADA")

    if "pred_nivel_incidencia" in df.columns:
        df["pred_nivel_incidencia"] = df["pred_nivel_incidencia"].fillna("SIN_PREDICCION")

    if "proba_alta" in df.columns:
        df["proba_alta"] = pd.to_numeric(df["proba_alta"], errors="coerce").fillna(0)

    if "prob_alta_promedio" in df.columns:
        df["prob_alta_promedio"] = pd.to_numeric(df["prob_alta_promedio"], errors="coerce").fillna(0)

    if "prob_alta_maxima" in df.columns:
        df["prob_alta_maxima"] = pd.to_numeric(df["prob_alta_maxima"], errors="coerce").fillna(0)

    return df