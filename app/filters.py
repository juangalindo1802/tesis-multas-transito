import streamlit as st


def obtener_columna_probabilidad(df):
    if "proba_alta" in df.columns:
        return "proba_alta"
    if "prob_alta_promedio" in df.columns:
        return "prob_alta_promedio"
    if "prob_alta_maxima" in df.columns:
        return "prob_alta_maxima"
    return None


def obtener_columna_distrito(df):
    for col in ["distrito_recuperado", "distrito", "DISTRITO"]:
        if col in df.columns:
            return col
    return None


def obtener_columna_via(df):
    for col in ["via_recuperada", "via", "VIA"]:
        if col in df.columns:
            return col
    return None


def obtener_columna_nivel(df):
    for col in ["pred_nivel_incidencia", "nivel_incidencia"]:
        if col in df.columns:
            return col
    return None


def aplicar_filtros(df, modo):
    df_filtrado = df.copy()

    col_prob = obtener_columna_probabilidad(df_filtrado)
    col_distrito = obtener_columna_distrito(df_filtrado)
    col_via = obtener_columna_via(df_filtrado)
    col_nivel = obtener_columna_nivel(df_filtrado)

    st.sidebar.subheader("Filtros de consulta")

    if modo == "Diario":
        if "fecha_modelo" not in df_filtrado.columns:
            st.sidebar.warning("No existe la columna fecha_modelo.")
            return df_filtrado

        fechas = sorted(df_filtrado["fecha_modelo"].dropna().dt.date.unique())

        if not fechas:
            st.sidebar.warning("No hay fechas disponibles.")
            return df_filtrado

        fecha_sel = st.sidebar.selectbox(
            "Fecha futura a consultar",
            fechas,
            index=0
        )

        df_filtrado = df_filtrado[
            df_filtrado["fecha_modelo"].dt.date == fecha_sel
        ]

    else:
        if "anio_semana" in df_filtrado.columns:
            semanas = sorted(df_filtrado["anio_semana"].dropna().astype(str).unique())

            if semanas:
                semana_sel = st.sidebar.selectbox(
                    "Semana futura a consultar",
                    semanas
                )

                df_filtrado = df_filtrado[
                    df_filtrado["anio_semana"].astype(str) == semana_sel
                ]

        elif "fecha_inicio_semana" in df_filtrado.columns:
            semanas = sorted(df_filtrado["fecha_inicio_semana"].dropna().dt.date.unique())

            if semanas:
                semana_sel = st.sidebar.selectbox(
                    "Semana futura a consultar",
                    semanas
                )

                df_filtrado = df_filtrado[
                    df_filtrado["fecha_inicio_semana"].dt.date == semana_sel
                ]

    if col_distrito:
        distritos = ["Todos"] + sorted(
            df_filtrado[col_distrito].dropna().astype(str).unique()
        )

        distrito_sel = st.sidebar.selectbox("Distrito", distritos)

        if distrito_sel != "Todos":
            df_filtrado = df_filtrado[
                df_filtrado[col_distrito].astype(str) == distrito_sel
            ]

    if col_nivel:
        niveles = ["Todos"] + sorted(
            df_filtrado[col_nivel].dropna().astype(str).unique()
        )

        nivel_sel = st.sidebar.selectbox("Nivel predicho", niveles)

        if nivel_sel != "Todos":
            df_filtrado = df_filtrado[
                df_filtrado[col_nivel].astype(str) == nivel_sel
            ]

    if col_prob:
        prob_min = st.sidebar.slider(
            "Probabilidad mínima de alta incidencia",
            min_value=0.0,
            max_value=1.0,
            value=0.50,
            step=0.05
        )

        df_filtrado = df_filtrado[
            df_filtrado[col_prob] >= prob_min
        ]

    if col_via:
        texto_via = st.sidebar.text_input("Buscar vía o avenida")

        if texto_via.strip():
            df_filtrado = df_filtrado[
                df_filtrado[col_via].astype(str).str.contains(
                    texto_via.strip(),
                    case=False,
                    na=False
                )
            ]

    return df_filtrado