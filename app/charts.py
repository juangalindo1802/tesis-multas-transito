import pandas as pd
import plotly.express as px
import streamlit as st

from filters import get_probability_column


def show_kpis(df):
    """
    Muestra indicadores principales del conjunto filtrado.
    """
    if df.empty:
        st.warning("No hay datos disponibles para mostrar indicadores.")
        return

    total_registros = len(df)

    zonas = df["zona_id"].nunique() if "zona_id" in df.columns else 0

    prob_col = get_probability_column(df)
    prob_promedio = df[prob_col].mean() if prob_col else 0

    col1, col2, col3 = st.columns(3)

    col1.metric("Registros", f"{total_registros:,}")
    col2.metric("Zonas identificadas", f"{zonas:,}")
    col3.metric("Probabilidad alta promedio", f"{prob_promedio:.2%}")


def plot_niveles_incidencia(df):
    """
    Gráfico de distribución de niveles predichos.
    """
    if df.empty or "pred_nivel_incidencia" not in df.columns:
        st.info("No se encontró la columna de nivel de incidencia predicho.")
        return

    conteo = (
        df["pred_nivel_incidencia"]
        .value_counts()
        .reset_index()
    )

    conteo.columns = ["Nivel predicho", "Cantidad"]

    fig = px.bar(
        conteo,
        x="Nivel predicho",
        y="Cantidad",
        title="Distribución de niveles de incidencia predichos",
        text="Cantidad",
    )

    fig.update_layout(
        xaxis_title="Nivel de incidencia",
        yaxis_title="Cantidad de registros",
    )

    st.plotly_chart(fig, use_container_width=True)


def plot_top_distritos(df, top_n=10):
    """
    Gráfico de distritos con mayor cantidad de registros filtrados.
    """
    if df.empty or "distrito_recuperado" not in df.columns:
        st.info("No se encontró la columna distrito_recuperado.")
        return

    conteo = (
        df["distrito_recuperado"]
        .value_counts()
        .head(top_n)
        .reset_index()
    )

    conteo.columns = ["Distrito", "Cantidad"]

    fig = px.bar(
        conteo,
        x="Cantidad",
        y="Distrito",
        orientation="h",
        title=f"Top {top_n} distritos según registros filtrados",
        text="Cantidad",
    )

    fig.update_layout(
        xaxis_title="Cantidad de registros",
        yaxis_title="Distrito",
        yaxis={"categoryorder": "total ascending"},
    )

    st.plotly_chart(fig, use_container_width=True)


def plot_top_vias(df, top_n=10):
    """
    Gráfico de vías con mayor cantidad de registros filtrados.
    """
    if df.empty or "via_recuperada" not in df.columns:
        st.info("No se encontró la columna via_recuperada.")
        return

    conteo = (
        df["via_recuperada"]
        .value_counts()
        .head(top_n)
        .reset_index()
    )

    conteo.columns = ["Vía", "Cantidad"]

    fig = px.bar(
        conteo,
        x="Cantidad",
        y="Vía",
        orientation="h",
        title=f"Top {top_n} vías según registros filtrados",
        text="Cantidad",
    )

    fig.update_layout(
        xaxis_title="Cantidad de registros",
        yaxis_title="Vía",
        yaxis={"categoryorder": "total ascending"},
    )

    st.plotly_chart(fig, use_container_width=True)


def plot_ranking_zonas(df, top_n=15):
    """
    Ranking de zonas críticas según probabilidad de alta incidencia.
    """
    if df.empty:
        st.warning("No hay datos disponibles para el ranking.")
        return

    prob_col = get_probability_column(df)

    if not prob_col:
        st.info("No se encontró una columna de probabilidad de alta incidencia.")
        return

    if "zona_id" not in df.columns:
        st.info("No se encontró la columna zona_id.")
        return

    ranking = df.copy()
    ranking = ranking.sort_values(prob_col, ascending=False).head(top_n)

    fig = px.bar(
        ranking,
        x=prob_col,
        y="zona_id",
        orientation="h",
        title=f"Top {top_n} zonas con mayor probabilidad de alta incidencia",
        text=prob_col,
        hover_data=[
            col for col in [
                "distrito_recuperado",
                "via_recuperada",
                "pred_nivel_incidencia",
            ] if col in ranking.columns
        ],
    )

    fig.update_layout(
        xaxis_title="Probabilidad de alta incidencia",
        yaxis_title="Zona",
        yaxis={"categoryorder": "total ascending"},
    )

    fig.update_traces(texttemplate="%{text:.2%}")

    st.plotly_chart(fig, use_container_width=True)