import streamlit as st

from config import (
    PAGE_TITLE,
    PAGE_ICON,
    ARCHIVO_DIARIO,
    ARCHIVO_SEMANAL,
    ARCHIVO_RANKING_DIARIO,
    ARCHIVO_RANKING_SEMANAL,
    ARCHIVO_MAPA_DIARIO,
    ARCHIVO_MAPA_SEMANAL
)

from data_loader import cargar_datos, validar_datos
from filters import aplicar_filtros, obtener_columna_probabilidad

from views.dashboard import mostrar_dashboard
from views.map_view import mostrar_mapa
from views.traceability import mostrar_trazabilidad


st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout="wide"
)

st.title("🚦 Sistema Predictivo de Zonas con Alta Incidencia de Multas de Tránsito")

st.caption(
    "Dashboard interactivo para visualizar predicciones futuras, zonas críticas, "
    "mapas y trazabilidad del modelo predictivo."
)


datos = cargar_datos(
    ARCHIVO_DIARIO,
    ARCHIVO_SEMANAL,
    ARCHIVO_RANKING_DIARIO,
    ARCHIVO_RANKING_SEMANAL,
    ARCHIVO_MAPA_DIARIO,
    ARCHIVO_MAPA_SEMANAL
)

faltantes = validar_datos(datos)

if faltantes:
    st.warning("No se encontraron algunos archivos necesarios para mostrar la predicción futura.")
    st.write("Archivos o salidas faltantes:")

    for item in faltantes:
        st.code(item)

    st.stop()


st.sidebar.title("Panel de control")

modo = st.sidebar.radio(
    "Modo de predicción futura",
    ["Diario", "Semanal"],
    index=0
)

if modo == "Diario":
    df_base = datos["mapa_diario"].copy()

    if df_base.empty:
        df_base = datos["diario"].copy()

    descripcion_modo = (
        "Predicción diaria futura: permite seleccionar una fecha de febrero de 2026 "
        "y consultar las zonas con mayor probabilidad de alta incidencia."
    )

else:
    df_base = datos["mapa_semanal"].copy()

    if df_base.empty:
        df_base = datos["semanal"].copy()

    descripcion_modo = (
        "Predicción semanal futura: permite seleccionar una semana de febrero de 2026 "
        "y consultar las zonas con mayor probabilidad de alta incidencia acumulada."
    )

st.sidebar.info(descripcion_modo)

col_prob = obtener_columna_probabilidad(df_base)

if col_prob is None:
    st.error(
        "No se encontró ninguna columna de probabilidad. "
        "Se esperaba `proba_alta`, `prob_alta_promedio` o `prob_alta_maxima`."
    )
    st.stop()


df_filtrado = aplicar_filtros(df_base, modo)

if df_filtrado.empty:
    st.warning("No hay registros para los filtros seleccionados.")
    st.stop()

col_prob = obtener_columna_probabilidad(df_filtrado)

pagina = st.sidebar.radio(
    "Sección del sistema",
    [
        "RE 4.1 - Dashboard",
        "RE 4.2 - Mapa interactivo",
        "RE 4.3 - Trazabilidad"
    ]
)


if pagina == "RE 4.1 - Dashboard":
    mostrar_dashboard(df_filtrado, col_prob, modo)

elif pagina == "RE 4.2 - Mapa interactivo":
    mostrar_mapa(df_filtrado, col_prob, modo)

elif pagina == "RE 4.3 - Trazabilidad":
    mostrar_trazabilidad(df_filtrado, col_prob, modo)