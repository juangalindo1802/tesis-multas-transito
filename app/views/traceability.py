import streamlit as st

from filters import apply_common_filters


def mostrar_trazabilidad(pred_diario, pred_semanal):
    """
    RE 4.3:
    Incorporación de filtros de consulta y elementos de trazabilidad.
    """

    st.header("RE 4.3 - Trazabilidad y consulta de resultados")

    st.markdown(
        """
        Este módulo permite consultar los resultados del sistema predictivo mediante
        filtros por ubicación, fecha, semana, nivel de incidencia y probabilidad de alta
        incidencia. Además, permite revisar los registros asociados y exportarlos.
        """
    )

    modo = st.radio(
        "Seleccione el modo de consulta",
        options=["Diario", "Semanal"],
        horizontal=True,
        key="trazabilidad_modo",
    )

    if modo == "Diario":
        df = pred_diario
    else:
        df = pred_semanal

    df_filtrado = apply_common_filters(df, key_prefix="trazabilidad")

    st.subheader("Resultados filtrados")

    if df_filtrado.empty:
        st.warning("No hay registros que coincidan con los filtros seleccionados.")
        return

    st.dataframe(df_filtrado, use_container_width=True)

    csv = df_filtrado.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Descargar resultados filtrados en CSV",
        data=csv,
        file_name=f"resultados_trazabilidad_{modo.lower()}.csv",
        mime="text/csv",
    )

    st.subheader("Resumen de trazabilidad")

    total = len(df_filtrado)
    zonas = df_filtrado["zona_id"].nunique() if "zona_id" in df_filtrado.columns else 0
    distritos = (
        df_filtrado["distrito_recuperado"].nunique()
        if "distrito_recuperado" in df_filtrado.columns
        else 0
    )
    vias = (
        df_filtrado["via_recuperada"].nunique()
        if "via_recuperada" in df_filtrado.columns
        else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Registros filtrados", f"{total:,}")
    col2.metric("Zonas", f"{zonas:,}")
    col3.metric("Distritos", f"{distritos:,}")
    col4.metric("Vías", f"{vias:,}")