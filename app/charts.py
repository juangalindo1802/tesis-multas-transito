import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px

from filters import obtener_columna_distrito, obtener_columna_nivel


def mostrar_metricas(df, col_prob):
    col_nivel = obtener_columna_nivel(df)
    col_distrito = obtener_columna_distrito(df)

    total_zonas = df["zona_id"].nunique() if "zona_id" in df.columns else len(df)

    if col_nivel and "zona_id" in df.columns:
        zonas_altas = df[
            df[col_nivel].astype(str).str.lower() == "alta"
        ]["zona_id"].nunique()
    elif "zona_id" in df.columns:
        zonas_altas = df[df[col_prob] >= 0.70]["zona_id"].nunique()
    else:
        zonas_altas = len(df[df[col_prob] >= 0.70])

    prob_prom = df[col_prob].mean() if col_prob and not df.empty else np.nan

    if col_distrito and not df.empty:
        distrito_top = (
            df.groupby(col_distrito)[col_prob]
            .mean()
            .sort_values(ascending=False)
            .index[0]
        )
    else:
        distrito_top = "No disponible"

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Zonas consultadas", f"{total_zonas:,}")
    c2.metric("Zonas alta incidencia", f"{zonas_altas:,}")
    c3.metric("Prob. alta promedio", f"{prob_prom:.2%}" if pd.notna(prob_prom) else "N/D")
    c4.metric("Distrito con mayor prob.", distrito_top)


def mostrar_graficos(df, col_prob):
    col_distrito = obtener_columna_distrito(df)
    col_nivel = obtener_columna_nivel(df)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Distribución por nivel predicho")

        if col_nivel:
            conteo = df[col_nivel].value_counts().reset_index()
            conteo.columns = ["nivel", "cantidad"]

            fig = px.bar(
                conteo,
                x="nivel",
                y="cantidad",
                text="cantidad",
                title="Cantidad de zonas por nivel de incidencia"
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No se encontró columna de nivel predicho.")

    with col2:
        st.subheader("Top distritos por probabilidad promedio")

        if col_distrito:
            top_dist = (
                df.groupby(col_distrito)[col_prob]
                .mean()
                .sort_values(ascending=False)
                .head(10)
                .reset_index()
            )

            fig = px.bar(
                top_dist,
                x=col_prob,
                y=col_distrito,
                orientation="h",
                title="Top 10 distritos por probabilidad alta promedio"
            )

            fig.update_layout(yaxis={"categoryorder": "total ascending"})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No se encontró columna de distrito.")