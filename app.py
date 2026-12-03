import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Esperanza de Vida (OMS) - Dashboard", layout="wide"
)

st.title(
    "Análisis de Esperanza de Vida Global (OMS, 2000–2015) — Dashboard Interactivo"
)
st.caption(
    "Basado en el dataset Life Expectancy (WHO) y el análisis exploratorio de la Tarea 3."
)


@st.cache_data
def cargar_datos():
  df = pd.read_csv("Life Expectancy Data.csv")
  df.columns = df.columns.str.strip()
  bins = [0, 63.1, 75.7, 100]
  labels = ["Baja (<63.1)", "Media (63.1-75.7)", "Alta (>75.7)"]
  df["Nivel_Esperanza_Vida"] = pd.cut(
      df["Life expectancy"], bins=bins, labels=labels
  )
  return df


df = cargar_datos()

# Sidebar - Filtros interactivos
with st.sidebar:
  st.header("Filtros interactivos")
  estados = sorted(df["Status"].dropna().unique().tolist())
  estados_sel = st.multiselect(
      "Estado del país (Status):", options=estados, default=estados
  )

  min_le = float(np.floor(df["Life expectancy"].min()))
  max_le = float(np.ceil(df["Life expectancy"].max()))
  rango_le = st.slider(
      "Rango de esperanza de vida (años):",
      min_value=min_le,
      max_value=max_le,
      value=(min_le, max_le),
  )

df_filtrado = df[
    (df["Status"].isin(estados_sel))
    & (df["Life expectancy"].between(rango_le[0], rango_le[1]))
].copy()

# Sección 1: Exploración de datos
st.header("1. Exploración de datos")
col1, col2, col3 = st.columns(3)
col1.metric("Registros filtrados", f"{len(df_filtrado):,}")
col2.metric(
    "Esperanza de vida media (años)",
    (
        f"{df_filtrado['Life expectancy'].mean():.2f}"
        if len(df_filtrado) > 0
        else "N/A"
    ),
)
col3.metric(
    "Desviación estándar (años)",
    (
        f"{df_filtrado['Life expectancy'].std():.2f}"
        if len(df_filtrado) > 0
        else "N/A"
    ),
)

st.dataframe(
    df_filtrado[[
        "Country",
        "Year",
        "Status",
        "Life expectancy",
        "Nivel_Esperanza_Vida",
        "Schooling",
        "Adult Mortality",
    ]].head(200),
    use_container_width=True,
)

# Sección 2: Visualizaciones (gráficos de la Tarea 3 actualizables)
st.header("2. Visualizaciones")
if len(df_filtrado) > 0:
  g1, g2 = st.columns(2)

  with g1:
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.boxplot(
        data=df_filtrado, x="Status", y="Life expectancy", palette="Set2", ax=ax1
    )
    ax1.set_title("Esperanza de vida según nivel de desarrollo")
    ax1.set_xlabel("Estado del país")
    ax1.set_ylabel("Esperanza de vida (años)")
    st.pyplot(fig1)
    plt.close(fig1)

  with g2:
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.scatterplot(
        data=df_filtrado,
        x="Schooling",
        y="Life expectancy",
        hue="Status",
        alpha=0.6,
        ax=ax2,
    )
    ax2.set_title("Años de escolaridad vs. Esperanza de vida")
    ax2.set_xlabel("Años promedio de escolaridad")
    ax2.set_ylabel("Esperanza de vida (años)")
    st.pyplot(fig2)
    plt.close(fig2)

  fig3, ax3 = plt.subplots(figsize=(10, 4))
  tendencia = (
      df_filtrado.groupby(["Year", "Status"])["Life expectancy"]
      .mean()
      .reset_index()
  )
  sns.lineplot(
      data=tendencia,
      x="Year",
      y="Life expectancy",
      hue="Status",
      marker="o",
      ax=ax3,
  )
  ax3.set_title("Evolución promedio de la esperanza de vida en el tiempo")
  ax3.set_xlabel("Año")
  ax3.set_ylabel("Esperanza de vida promedio (años)")
  st.pyplot(fig3)
  plt.close(fig3)
else:
  st.warning("No hay registros con los filtros seleccionados.")

# Sección 3: Validación estadística
st.header("3. Validación estadística")
st.write(
    "En la comparación general del dataset entre países desarrollados"
    " (promedio de 79.20 años) y en desarrollo (promedio de 67.11 años), la"
    " prueba t de Welch arrojó un estadístico t cercano a 47.87 y un valor p"
    " menor a 0.0001. En palabras sencillas, esta diferencia de unos 12 años"
    " entre ambos grupos no ocurre por casualidad, sino que refleja un patrón"
    " consistente en los datos."
)

# Sección 4: Hallazgos / Narrativa para audiencia no técnica
st.header("4. Hallazgos y lectura para toma de decisiones")
st.markdown("""
**¿Qué analicé?** Revisé 2.938 registros de 193 países entre 2000 y 2015 provenientes de la OMS, enfocándome en la esperanza de vida y su relación con factores como el nivel de desarrollo, la escolaridad y la mortalidad adulta.

**¿Qué encontré?** Los países catalogados como desarrollados tienen en promedio cerca de 12 años más de esperanza de vida que los países en desarrollo, y los años de escolaridad muestran una relación positiva marcada con una mayor longevidad, mientras que una mayor mortalidad adulta se asocia con menores años de vida. Entre 2000 y 2015 la tendencia general fue ascendente, aunque persisten casos muy bajos asociados a crisis o epidemias.

**¿Qué significa?** Que mejorar la esperanza de vida no depende de un solo indicador aislado, sino de condiciones estructurales y sociales en las que conviven educación, salud y estabilidad. Además, dentro de los países en desarrollo existen realidades muy distintas que requieren mirar más allá del promedio general.

**¿Qué se recomendaría?** Priorizar acciones preventivas y de salud pública enfocadas en reducir la mortalidad adulta y ampliar el acceso educativo en las regiones o grupos con menor esperanza de vida, revisando siempre los casos críticos puntuales antes de tomar decisiones generales.
""")