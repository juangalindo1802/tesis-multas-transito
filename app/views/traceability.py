import streamlit as st


def mostrar_trazabilidad(df_filtrado, col_prob, modo):
    st.header("RE 4.3 - Filtros de consulta y trazabilidad de resultados")

    st.markdown(
        f"""
        Esta sección permite revisar la trazabilidad de las predicciones generadas
        por el sistema en el modo **{modo.lower()}**.
        
        Cada registro conserva información de zona, ubicación, periodo consultado,
        nivel predicho y probabilidad de alta incidencia.
        """
    )

    st.subheader("Tabla de trazabilidad de predicciones")

    columnas_preferidas = [
        "zona_id",
        "fecha_modelo",
        "anio_semana",
        "fecha_inicio_semana",
        "fecha_fin_semana",
        "distrito_recuperado",
        "via_recuperada",
        "lat_centro",
        "lon_centro",
        "pred_nivel_incidencia",
        "proba_alta",
        "prob_alta_promedio",
        "prob_alta_maxima",
        "dias_pred_alta",
        "dias_evaluados"
    ]

    columnas = [
        col for col in columnas_preferidas
        if col in df_filtrado.columns
    ]

    if columnas:
        st.dataframe(
            df_filtrado[columnas].sort_values(col_prob, ascending=False),
            use_container_width=True
        )
    else:
        st.dataframe(df_filtrado, use_container_width=True)

    csv = df_filtrado.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Descargar resultados filtrados CSV",
        data=csv,
        file_name="resultados_filtrados_prediccion.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("Lectura del resultado")

    st.markdown(
        """
        La predicción no representa la ocurrencia exacta de una multa individual,
        sino una estimación del **nivel relativo de incidencia esperado** para una zona
        y periodo determinados.

        En este sistema:

        - **Baja incidencia**: zona con menor probabilidad relativa de concentración de multas.
        - **Media incidencia**: zona con comportamiento intermedio.
        - **Alta incidencia**: zona con mayor probabilidad relativa de concentración de multas.

        La columna de probabilidad permite ordenar y priorizar las zonas con mayor riesgo relativo.
        """
    )