import folium
import pandas as pd

from filters import (
    obtener_columna_distrito,
    obtener_columna_via,
    obtener_columna_nivel
)


def crear_mapa(df, col_prob):
    if df.empty:
        return None

    if "lat_centro" not in df.columns or "lon_centro" not in df.columns:
        return None

    df_mapa = df.dropna(subset=["lat_centro", "lon_centro"]).copy()

    if df_mapa.empty:
        return None

    centro_lat = df_mapa["lat_centro"].mean()
    centro_lon = df_mapa["lon_centro"].mean()

    mapa = folium.Map(
        location=[centro_lat, centro_lon],
        zoom_start=11,
        tiles="CartoDB positron"
    )

    col_distrito = obtener_columna_distrito(df_mapa)
    col_via = obtener_columna_via(df_mapa)
    col_nivel = obtener_columna_nivel(df_mapa)

    df_mapa = df_mapa.sort_values(col_prob, ascending=False).head(300)

    for _, row in df_mapa.iterrows():
        prob = float(row.get(col_prob, 0)) if pd.notna(row.get(col_prob, 0)) else 0

        zona = row.get("zona_id", "Sin zona")
        distrito = row.get(col_distrito, "Sin distrito") if col_distrito else "Sin distrito"
        via = row.get(col_via, "Sin vía") if col_via else "Sin vía"
        nivel = row.get(col_nivel, "Sin nivel") if col_nivel else "Sin nivel"

        popup = f"""
        <b>Zona:</b> {zona}<br>
        <b>Distrito:</b> {distrito}<br>
        <b>Vía:</b> {via}<br>
        <b>Nivel predicho:</b> {nivel}<br>
        <b>Probabilidad alta:</b> {prob:.2%}<br>
        """

        if "fecha_modelo" in row.index and pd.notna(row.get("fecha_modelo")):
            popup += f"<b>Fecha:</b> {row.get('fecha_modelo')}<br>"

        if "anio_semana" in row.index and pd.notna(row.get("anio_semana")):
            popup += f"<b>Semana:</b> {row.get('anio_semana')}<br>"

        if "dias_pred_alta" in row.index:
            popup += f"<b>Días predichos como alta:</b> {row.get('dias_pred_alta')}<br>"

        if "dias_evaluados" in row.index:
            popup += f"<b>Días evaluados:</b> {row.get('dias_evaluados')}<br>"

        radio = max(4, min(18, prob * 20))

        folium.CircleMarker(
            location=[row["lat_centro"], row["lon_centro"]],
            radius=radio,
            popup=folium.Popup(popup, max_width=330),
            tooltip=f"{distrito} | Prob. alta: {prob:.1%}",
            fill=True,
            fill_opacity=0.70,
            opacity=0.80
        ).add_to(mapa)

    return mapa