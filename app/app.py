import streamlit as st

st.set_page_config(
    page_title="Sistema Predictivo de Multas de Tránsito",
    page_icon="🚦",
    layout="wide"
)

st.title("Sistema Predictivo para la Identificación de Zonas con Alta Incidencia de Multas de Tránsito")
st.markdown("""
Este dashboard permite visualizar e interpretar los resultados del sistema predictivo,
incluyendo zonas con alta incidencia de multas, nivel relativo de riesgo, filtros de consulta
y elementos de trazabilidad.
""")

st.info("Usa el menú lateral para navegar entre las secciones del dashboard.")