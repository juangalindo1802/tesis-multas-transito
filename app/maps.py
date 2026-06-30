import folium
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

from filters import get_probability_column


def get_lat_lon_columns(df):
    """
    Detecta columnas de latitud y longitud.
    """
    lat_candidates = ["lat_centro", "latitud", "latitud_original", "lat"]
    lon_candidates = ["lon_centro", "longitud", "longitud_original", "lon"]

    lat_col = None
    lon_col = None

    for col in lat_candidates:
        if col in df.columns:
            lat_col = col
            break

    for col in lon_candidates:
        if col in df.columns:
            lon_col = col
            break

    return lat_col, lon_col


def create_map(df):
    """
    Crea un mapa interactivo con Folium.
    """
    if df.empty:
        return None

    lat_col, lon_col = get_lat_lon_columns(df)

    if not lat_col or not lon_col:
        st.error("No se encontraron columnas de latitud y longitud para construir el mapa.")
        return None

    map_df = df.copy()
    map_df[lat_col] = pd.to_numeric(map_df[lat_col], errors="coerce")
    map_df[lon_col] = pd.to_numeric(map_df[lon_col], errors="coerce")
    map_df = map_df.dropna(subset=[lat_col, lon_col])

    if map_df.empty:
        st.warning("No hay coordenadas válidas para mostrar en el mapa.")
        return None

    center_lat = map_df[lat_col].mean()
    center_lon = map_df[lon_col].mean()

    m = folium.Map(
        location=[center_lat, center_lon],
        zoom_start=11,
        tiles="CartoDB positron",
    )

    prob_col = get_probability_column(map_df)

    for _, row in map_df.iterrows():
        prob = row[prob_col] if prob_col else 0

        nivel = row.get("pred_nivel_incidencia", "SIN_PREDICCION")
        zona = row.get("zona_id", "SIN_ZONA")
        distrito = row.get("distrito_recuperado", "SIN_DISTRITO_RECUPERADO")
        via = row.get("via_recuperada", "SIN_VIA_RECUPERADA")

        fecha = row.get("fecha_modelo", "")
        semana = row.get("anio_semana", "")

        popup_html = f"""
        <b>Zona:</b> {zona}<br>
        <b>Distrito:</b> {distrito}<br>
        <b>Vía:</b> {via}<br>
        <b>Nivel predicho:</b> {nivel}<br>
        <b>Probabilidad alta:</b> {prob:.2%}<br>
        <b>Fecha:</b> {fecha}<br>
        <b>Semana:</b> {semana}
        """

        # Tamaño del círculo según probabilidad
        radius = 5 + (prob * 15)

        folium.CircleMarker(
            location=[row[lat_col], row[lon_col]],
            radius=radius,
            popup=folium.Popup(popup_html, max_width=350),
            tooltip=f"Zona {zona} - Prob. alta: {prob:.2%}",
            fill=True,
            fill_opacity=0.65,
            opacity=0.8,
        ).add_to(m)

    return m


def show_map(df):
    """
    Renderiza el mapa en Streamlit.
    """
    mapa = create_map(df)

    if mapa is not None:
        st_folium(mapa, width=None, height=600)