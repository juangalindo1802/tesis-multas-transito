import streamlit as st

from config import APP_TITLE, APP_SUBTITLE
from data_loader import load_all_data, prepare_dataframe

from views.dashboard import mostrar_dashboard
from views.map_view import mostrar_mapa
from views.traceability import mostrar_trazabilidad


def main():
    st.set_page_config(
        page_title="Sistema Predictivo de Multas",
        page_icon="🚦",
        layout="wide",
    )

    st.title(APP_TITLE)
    st.caption(APP_SUBTITLE)

    st.markdown(
        """
        Aplicación desarrollada para representar los resultados del sistema predictivo
        orientado a identificar zonas con alta incidencia de multas de tránsito en Lima
        Metropolitana.
        """
    )

    data = load_all_data()

    pred_diario = prepare_dataframe(data["pred_diario"])
    pred_semanal = prepare_dataframe(data["pred_semanal"])
    ranking_diario = prepare_dataframe(data["ranking_diario"])
    ranking_semanal = prepare_dataframe(data["ranking_semanal"])
    mapa_diario = prepare_dataframe(data["mapa_diario"])
    mapa_semanal = prepare_dataframe(data["mapa_semanal"])

    st.sidebar.title("Navegación")

    modulo = st.sidebar.radio(
        "Seleccione un módulo",
        options=[
            "RE 4.1 - Dashboard",
            "RE 4.2 - Mapa interactivo",
            "RE 4.3 - Trazabilidad",
        ],
    )

    if modulo == "RE 4.1 - Dashboard":
        mostrar_dashboard(
            pred_diario=pred_diario,
            pred_semanal=pred_semanal,
            ranking_diario=ranking_diario,
            ranking_semanal=ranking_semanal,
        )

    elif modulo == "RE 4.2 - Mapa interactivo":
        mostrar_mapa(
            mapa_diario=mapa_diario,
            mapa_semanal=mapa_semanal,
        )

    elif modulo == "RE 4.3 - Trazabilidad":
        mostrar_trazabilidad(
            pred_diario=pred_diario,
            pred_semanal=pred_semanal,
        )


if __name__ == "__main__":
    main()