import streamlit as st

from charts import (
    show_kpis,
    plot_niveles_incidencia,
    plot_top_distritos,
    plot_top_vias,
    plot_ranking_zonas,
)
from filters import apply_common_filters


def mostrar_dashboard(pred_diario, pred_semanal, ranking_diario, ranking_semanal):
    """
    RE 4.1:
    Dashboard interactivo para visualizar resultados analíticos y predictivos.
    """

    st.header("RE 4.1 - Dashboard interactivo")

    st.markdown(
        """
        Este módulo presenta los resultados predictivos del sistema mediante indicadores,
        gráficos y rankings de zonas con mayor probabilidad de alta incidencia de multas.
        """
    )

    modo = st.radio(
        "Seleccione el modo de visualización",
        options=["Diario", "Semanal"],
        horizontal=True,
        key="dashboard_modo",
    )

    if modo == "Diario":
        df_pred = pred_diario
        df_ranking = ranking_diario
    else:
        df_pred = pred_semanal
        df_ranking = ranking_semanal

    df_filtrado = apply_common_filters(df_pred, key_prefix="dashboard")

    st.subheader("Indicadores principales")
    show_kpis(df_filtrado)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        plot_niveles_incidencia(df_filtrado)

    with col2:
        plot_top_distritos(df_filtrado)

    st.divider()

    plot_top_vias(df_filtrado)

    st.divider()

    st.subheader("Ranking de zonas críticas")

    if df_ranking.empty:
        st.warning("No se encontró información de ranking.")
    else:
        plot_ranking_zonas(df_ranking)

        with st.expander("Ver tabla de ranking"):
            st.dataframe(df_ranking, use_container_width=True)