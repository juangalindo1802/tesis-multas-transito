import streamlit as st
from streamlit_folium import st_folium

from maps import crear_mapa


def mostrar_mapa(df_filtrado, col_prob, modo):
    st.header("RE 4.2 - Representación geográfica de zonas críticas")

    st.markdown(
        f"""
        Esta sección representa en un mapa las zonas identificadas con mayor probabilidad
        de alta incidencia de multas en el modo **{modo.lower()}**.
        
        Cada punto corresponde a una zona geográfica. El tamaño del punto se relaciona
        con la probabilidad de alta incidencia estimada por el modelo.
        """
    )

    mapa = crear_mapa(df_filtrado, col_prob)

    if mapa is None:
        st.error(
            "No fue posible construir el mapa. Verifica que existan las columnas "
            "`lat_centro` y `lon_centro` en las salidas de RE 3.3."
        )
    else:
        st_folium(mapa, width=None, height=620)

    st.info(
        "Interpretación: el mapa permite visualizar territorialmente las zonas con mayor "
        "probabilidad de alta incidencia para el periodo futuro consultado."
    )