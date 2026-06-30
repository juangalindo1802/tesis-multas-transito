import streamlit as st

from filters import apply_common_filters
from maps import show_map


def mostrar_mapa(mapa_diario, mapa_semanal):
    """
    RE 4.2:
    Representación geográfica de las zonas identificadas con alta incidencia
    mediante mapas interactivos.
    """

    st.header("RE 4.2 - Mapa interactivo de zonas críticas")

    st.markdown(
        """
        Este módulo representa geográficamente las zonas identificadas por el sistema
        predictivo, permitiendo ubicar espacialmente los sectores con mayor probabilidad
        de alta incidencia de multas.
        """
    )

    modo = st.radio(
        "Seleccione el modo de visualización",
        options=["Diario", "Semanal"],
        horizontal=True,
        key="mapa_modo",
    )

    if modo == "Diario":
        df_mapa = mapa_diario
    else:
        df_mapa = mapa_semanal

    df_filtrado = apply_common_filters(df_mapa, key_prefix="mapa")

    st.subheader("Mapa de predicciones")

    if df_filtrado.empty:
        st.warning("No hay registros para mostrar en el mapa con los filtros seleccionados.")
    else:
        show_map(df_filtrado)

    with st.expander("Ver datos utilizados en el mapa"):
        st.dataframe(df_filtrado, use_container_width=True)