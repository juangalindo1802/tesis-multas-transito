import streamlit as st


def get_probability_column(df):
    """
    Detecta la columna de probabilidad de alta incidencia.
    """
    if "proba_alta" in df.columns:
        return "proba_alta"
    if "prob_alta_promedio" in df.columns:
        return "prob_alta_promedio"
    if "prob_alta_maxima" in df.columns:
        return "prob_alta_maxima"
    return None


def apply_common_filters(df, key_prefix=""):
    """
    Aplica filtros comunes:
    - fecha o semana
    - distrito
    - vía
    - nivel predicho
    - probabilidad mínima
    """
    if df.empty:
        return df

    filtered = df.copy()

    st.sidebar.subheader("Filtros de consulta")

    # Filtro por fecha diaria
    if "fecha_modelo" in filtered.columns:
        fechas = sorted(filtered["fecha_modelo"].dropna().unique())

        if fechas:
            selected_fecha = st.sidebar.selectbox(
                "Fecha",
                options=fechas,
                format_func=lambda x: str(x.date()) if hasattr(x, "date") else str(x),
                key=f"{key_prefix}_fecha",
            )
            filtered = filtered[filtered["fecha_modelo"] == selected_fecha]

    # Filtro por semana
    if "anio_semana" in filtered.columns:
        semanas = sorted(filtered["anio_semana"].dropna().unique())

        if semanas:
            selected_semana = st.sidebar.selectbox(
                "Semana",
                options=semanas,
                key=f"{key_prefix}_semana",
            )
            filtered = filtered[filtered["anio_semana"] == selected_semana]

    # Filtro por distrito
    if "distrito_recuperado" in filtered.columns:
        distritos = ["Todos"] + sorted(filtered["distrito_recuperado"].dropna().unique().tolist())

        selected_distrito = st.sidebar.selectbox(
            "Distrito",
            options=distritos,
            key=f"{key_prefix}_distrito",
        )

        if selected_distrito != "Todos":
            filtered = filtered[filtered["distrito_recuperado"] == selected_distrito]

    # Filtro por vía
    if "via_recuperada" in filtered.columns:
        vias = ["Todas"] + sorted(filtered["via_recuperada"].dropna().unique().tolist())

        selected_via = st.sidebar.selectbox(
            "Vía",
            options=vias,
            key=f"{key_prefix}_via",
        )

        if selected_via != "Todas":
            filtered = filtered[filtered["via_recuperada"] == selected_via]

    # Filtro por nivel predicho
    if "pred_nivel_incidencia" in filtered.columns:
        niveles = ["Todos"] + sorted(filtered["pred_nivel_incidencia"].dropna().unique().tolist())

        selected_nivel = st.sidebar.selectbox(
            "Nivel de incidencia predicho",
            options=niveles,
            key=f"{key_prefix}_nivel",
        )

        if selected_nivel != "Todos":
            filtered = filtered[filtered["pred_nivel_incidencia"] == selected_nivel]

    # Filtro por probabilidad mínima
    prob_col = get_probability_column(filtered)

    if prob_col:
        min_prob = st.sidebar.slider(
            "Probabilidad mínima de alta incidencia",
            min_value=0.0,
            max_value=1.0,
            value=0.0,
            step=0.05,
            key=f"{key_prefix}_prob",
        )

        filtered = filtered[filtered[prob_col] >= min_prob]

    return filtered