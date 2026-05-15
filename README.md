# Tesis - Sistema Predictivo de Multas de Tránsito

Este repositorio contiene la estructura técnica del proyecto de tesis:

**Desarrollo de un Sistema Predictivo para la Identificación de Zonas con Alta Incidencia de Multas de Tránsito en el Perú Usando Machine Learning**

El proyecto tiene como objetivo construir un sistema predictivo basado en machine learning para identificar zonas con alta incidencia de multas de tránsito en Lima Metropolitana, a partir del análisis de datasets históricos oficiales correspondientes al periodo 2023–2026.

## Descripción general

La solución se organiza en cuatro etapas principales:

1. **Integración, depuración y estandarización de datos**
   - Consolidación de datasets oficiales.
   - Limpieza de registros.
   - Validación de coordenadas.
   - Recuperación de distrito y vía.
   - Generación de diccionario de datos y metadatos.

2. **Análisis espacial y temporal**
   - Análisis exploratorio de infracciones.
   - Identificación de patrones por fecha, hora, distrito, vía y tipo de infracción.
   - Identificación de zonas con mayor concentración.
   - Preparación de variables para modelado.

3. **Modelado predictivo**
   - Construcción de datasets de modelado diario y semanal.
   - Entrenamiento de modelos de machine learning.
   - Evaluación mediante métricas de clasificación.
   - Generación de predicciones para identificar zonas críticas.

4. **Visualización de resultados**
   - Dashboard interactivo.
   - Mapas de zonas críticas.
   - Filtros para consulta e interpretación de resultados.

## Estructura del proyecto

```text
tesis-multas-transito/
│
├── app/                    # Aplicación de visualización y dashboard
├── data-raw/               # Archivos fuente iniciales no generados por el proyecto
├── data-intermediate/      # Archivos intermedios generados durante el procesamiento
├── data-processed/         # Datasets finales procesados
├── docs/                   # Reportes, diccionario de datos, metadatos y documentación
├── figures/                # Figuras y gráficos generados
├── maps/                   # Mapas HTML generados
├── models/                 # Modelos entrenados serializados
├── notebooks/              # Cuadernos Jupyter del desarrollo metodológico
├── results/                # Resultados exportados: métricas, rankings y predicciones
├── requirements.txt        # Dependencias del proyecto
└── README.md               # Descripción del repositorio
```

## Sobre la carpeta `data-raw`

La carpeta `data-raw` contiene los archivos fuente utilizados como entrada inicial del proyecto. Estos archivos no son generados por los cuadernos, sino que fueron incorporados desde el inicio como insumos para el procesamiento.

Dentro de esta carpeta se consideran principalmente:

- Los datasets oficiales originales de infracciones de tránsito en formato Excel.
- El catálogo normativo de códigos de infracción.
- Las capas geográficas auxiliares utilizadas para la validación geoespacial.
- La capa distrital utilizada para recuperar o validar distritos.
- La capa vial utilizada para recuperar vías cercanas y calcular indicadores de ajuste vial.

Estos archivos constituyen la base del proceso de integración, limpieza, validación geoespacial, análisis y modelado. Sin embargo, por su tamaño y naturaleza documental, no se almacenan directamente en GitHub. En la tesis, estos archivos se respaldan mediante enlaces externos de Drive para preservar la trazabilidad y facilitar su consulta.

## Datos y evidencias externas

Debido al tamaño de los archivos, los datasets oficiales, archivos procesados, modelos entrenados, mapas y resultados generados se almacenan en carpetas externas de Drive.

El repositorio GitHub contiene principalmente:

- Cuadernos Jupyter.
- Scripts del proyecto.
- Estructura técnica.
- Código de la aplicación.
- Documentación base.
- Figuras livianas, si corresponde.

Los archivos pesados o documentales se encuentran en Drive, incluyendo:

- Documentos de solicitud y confirmación de entrega de datos.
- Datasets oficiales originales.
- Fuentes auxiliares.
- Resultados generados del O1.
- Resultados generados del O2.
- Resultados generados del O3.

## Cuadernos principales

Los cuadernos se organizan según objetivo específico y resultado esperado.

### Objetivo 1: Integración, limpieza y documentación de datos

```text
O1_RE11_integracion_datasets.ipynb
O1_RE12_limpieza_validacion_geoespacial.ipynb
O1_RE13_diccionario_metadatos.ipynb
```

### Objetivo 2: Análisis exploratorio, patrones y variables de modelado

```text
O2_RE21_analisis_exploratorio.ipynb
O2_RE22_patrones_espaciotemporales.ipynb
O2_RE23_variables_modelado.ipynb
```

### Objetivo 3: Entrenamiento, evaluación y predicción

```text
O3_RE31_entrenamiento_modelos.ipynb
O3_RE32_evaluacion_modelos.ipynb
O3_RE33_prediccion_zonas_criticas.ipynb
```

## Dependencias del proyecto

El proyecto utiliza librerías de Python para procesamiento de datos, análisis exploratorio, análisis geoespacial, modelado predictivo y visualización interactiva. Las dependencias principales se encuentran registradas en el archivo `requirements.txt`.

Las principales categorías de dependencias son:

### Procesamiento y análisis de datos

- `pandas`: manipulación, limpieza, integración y análisis de datos tabulares.
- `numpy`: operaciones numéricas y soporte para cálculos vectorizados.
- `openpyxl`: lectura de archivos Excel `.xlsx`.
- `pyarrow`: lectura y escritura de archivos en formato `.parquet`.

### Visualización de datos

- `matplotlib`: generación de gráficos estadísticos.
- `seaborn`: visualizaciones exploratorias y comparativas.
- `plotly`: gráficos interactivos para análisis y dashboard.

### Análisis geoespacial

- `geopandas`: manejo de datos geográficos y operaciones espaciales.
- `shapely`: operaciones geométricas.
- `folium`: generación de mapas interactivos.
- `branca`: soporte para elementos visuales en mapas Folium.
- `geopy`: geocodificación y operaciones relacionadas con ubicaciones.
- `fiona`: lectura y escritura de archivos geoespaciales.
- `pyproj`: transformaciones de sistemas de coordenadas.
- `rtree`: indexación espacial para mejorar operaciones geográficas.
- `streamlit-folium`: integración de mapas Folium dentro de Streamlit.

### Modelado predictivo

- `scikit-learn`: entrenamiento, evaluación y comparación de modelos de machine learning.
- `joblib`: almacenamiento y carga de modelos entrenados.

### Dashboard e interfaz

- `streamlit`: construcción de la aplicación interactiva para visualizar resultados.
- `streamlit-folium`: visualización de mapas interactivos dentro del dashboard.

## Instalación del entorno

Se recomienda crear un entorno virtual para aislar las dependencias del proyecto.

### Crear entorno virtual

```bash
python -m venv .venv
```

### Activar entorno virtual

En Windows CMD:

```bash
.venv\Scripts\activate
```

En PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

En Git Bash:

```bash
source .venv/Scripts/activate
```

### Instalar dependencias

Una vez activado el entorno virtual, instalar las dependencias con:

```bash
pip install -r requirements.txt
```

### Verificar instalación

Para verificar que las dependencias principales se instalaron correctamente, se puede ejecutar:

```bash
python -c "import pandas, numpy, sklearn, geopandas, streamlit, folium; print('Dependencias instaladas correctamente')"
```

## Archivo `requirements.txt`

El archivo `requirements.txt` contiene las librerías necesarias para ejecutar los notebooks, generar los resultados y levantar el dashboard.

Una versión base del archivo puede contener:

```text
pandas
numpy
openpyxl
pyarrow
matplotlib
seaborn
plotly
geopandas
shapely
folium
branca
geopy
fiona
pyproj
rtree
streamlit
streamlit-folium
scikit-learn
joblib
```

En caso de instalar una nueva dependencia durante el desarrollo, se recomienda actualizar el archivo con:

```bash
pip freeze > requirements.txt
```

## Ejecución de notebooks

Los cuadernos deben ejecutarse siguiendo el orden metodológico del proyecto, ya que cada etapa genera archivos que son utilizados por las siguientes.

Orden recomendado:

```text
1. O1_RE11_integracion_datasets.ipynb
2. O1_RE12_limpieza_validacion_geoespacial.ipynb
3. O1_RE13_diccionario_metadatos.ipynb
4. O2_RE21_analisis_exploratorio.ipynb
5. O2_RE22_patrones_espaciotemporales.ipynb
6. O2_RE23_variables_modelado.ipynb
7. O3_RE31_entrenamiento_modelos.ipynb
8. O3_RE32_evaluacion_modelos.ipynb
9. O3_RE33_prediccion_zonas_criticas.ipynb
```

## Ejecución del dashboard

Para ejecutar la aplicación de visualización:

```bash
streamlit run app/app.py
```

Si el proyecto usa una estructura distinta dentro de `app/`, verificar el archivo principal correspondiente antes de ejecutar el comando.

## Consideraciones sobre archivos excluidos

Algunos archivos y carpetas no se suben directamente a GitHub debido a su tamaño o naturaleza documental. Entre ellos se encuentran:

```text
data-raw/
data-intermediate/
data-processed/
models/
maps/
results/
.venv/
```

Estos archivos se respaldan externamente en Drive y se documentan en la tesis mediante enlaces de evidencia. El repositorio GitHub conserva principalmente la estructura técnica, notebooks, scripts, aplicación y documentación necesaria para comprender y reproducir el flujo metodológico.

## Finalidad del repositorio

La finalidad de este repositorio es documentar y preservar el flujo técnico del proyecto, permitiendo revisar la lógica metodológica, los cuadernos de procesamiento, el análisis exploratorio, el entrenamiento de modelos y la aplicación de visualización.

Los datos originales, archivos procesados, modelos entrenados y resultados pesados se gestionan en almacenamiento externo para evitar problemas de tamaño en GitHub y mantener una trazabilidad documental más clara.

## Autor

Juan Carlos Galindo Alvarado  
Pontificia Universidad Católica del Perú  
Ingeniería Informática