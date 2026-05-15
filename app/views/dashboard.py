import streamlit as st

from filters import (
    obtener_columna_distrito,
    obtener_columna_via,
    obtener_columna_nivel
)
from charts import mostrar_metricas, mostrar_graficos


def mostrar_dashboard(df_filtrado, col_prob, modo):
    st.header("RE 4.1 - Dashboard interactivo de resultados predictivos")

    st.markdown(
        f"""
        Esta sección presenta el resumen de la **predicción futura en modo {modo.lower()}**.
        Permite visualizar métricas generales, distribución por nivel de incidencia,
        ranking de zonas críticas y concentración por distrito.
        """
    )

    mostrar_metricas(df_filtrado, col_prob)

    st.divider()

    mostrar_graficos(df_filtrado, col_prob)

    st.divider()

    st.subheader("Ranking de zonas con mayor probabilidad de alta incidencia")

    col_distrito = obtener_columna_distrito(df_filtrado)
    col_via = obtener_columna_via(df_filtrado)
    col_nivel = obtener_columna_nivel(df_filtrado)

    columnas_ranking = [
        "zona_id",
        "fecha_modelo",
        "anio_semana",
        "fecha_inicio_semana",
        col_distrito,
        col_via,
        col_nivel,
        col_prob,
        "lat_centro",
        "lon_centro"
    ]

    columnas_ranking = [
        col for col in columnas_ranking
        if col and col in df_filtrado.columns
    ]

    st.dataframe(
        df_filtrado[columnas_ranking]
        .sort_values(col_prob, ascending=False)
        .head(30),
        use_container_width=True
    )

    st.info(
        "Interpretación: las zonas ubicadas en las primeras posiciones presentan mayor "
        "probabilidad relativa de alta incidencia de multas para la fecha o semana futura seleccionada."
    )