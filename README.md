# Análisis de Esperanza de Vida Global (OMS, 2000–2015) — Dashboard Interactivo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://dashboard-esperanza-vida-oms-8ym8qvrn3zyfatkfzohab3.streamlit.app/)

## Descripción del proyecto
Este proyecto transforma en un dashboard interactivo el Análisis Exploratorio de Datos (EDA) realizado en la Tarea 3 del curso *Programación para el análisis de datos*. Utiliza el conjunto de datos **Life Expectancy (WHO)**, recopilado por el Observatorio Mundial de la Salud y las Naciones Unidas, con 2.938 registros de 193 países entre los años 2000 y 2015.

El propósito de esta aplicación es comunicar de forma clara, visual e interactiva los patrones asociados a la esperanza de vida a personas no técnicas, como directivos o tomadores de decisiones, sin necesidad de interpretar cálculos complejos ni tablas crudas. De este modo, permite explorar cómo cambian los indicadores al filtrar por nivel de desarrollo del país o por rangos de esperanza de vida.

## Vista previa del dashboard
![Dashboard funcionando](Captura%20de%20pantalla%202026-12-03%20184437.png)

## Enlace al dashboard publicado
* **Dashboard en vivo:** https://dashboard-esperanza-vida-oms-8ym8qvrn3zyfatkfzohab3.streamlit.app/

## Hallazgos principales del EDA
* **Brecha entre grupos:** Los países desarrollados presentan en promedio una esperanza de vida mayor (79.20 años) que los países en desarrollo (67.11 años), una diferencia estadísticamente significativa en el análisis realizado.
* **Relación con la educación:** Los años promedio de escolaridad (`Schooling`) muestran una correlación positiva fuerte con la esperanza de vida (`r = 0.75`).
* **Impacto de la mortalidad adulta:** La mortalidad adulta (`Adult Mortality`) presenta una relación negativa marcada (`r = -0.70`) con los años de vida esperados.
* **Tendencia en el tiempo:** Entre 2000 y 2015 se observa un avance general en la esperanza de vida promedio, aunque existen casos extremos muy bajos asociados a crisis puntuales o epidemias.

## Instalación y ejecución local
1. Clona o descarga este repositorio en tu equipo.
2. Abre una terminal dentro de la carpeta del proyecto.
3. Instala las dependencias necesarias ejecutando:
   ```bash
   pip install -r requirements.txt

 ## Información del autor y curso
* **Estudiante:** Brenda Julieth Franco Báez
* **Curso:** Programación para el análisis de datos (Código: 203238834) — Grupo 4
* **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
* **Fecha:** 3 de diciembre de 2026
