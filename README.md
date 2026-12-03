# Spotify-Dashboard
Visualización interactiva de datos de Spotify con Plotly y Dash

# Spotify Track Popularity Dashboard

## 1. Descripción del proyecto

Este proyecto consiste en el análisis exploratorio de datos musicales de Spotify mediante visualizaciones interactivas desarrolladas con Python, Plotly y Dash.

El objetivo principal es explorar las características de las canciones y analizar su popularidad, identificando patrones y relaciones entre diferentes variables musicales.

A través de un dashboard interactivo, el usuario puede seleccionar y consultar diez visualizaciones que facilitan la interpretación de los datos.

## 2. Dataset

Para el desarrollo del proyecto se utiliza el dataset **Spotify Track Popularity**, obtenido de Kaggle.

El archivo utilizado es `train.csv`, que contiene información de canciones y diferentes características musicales.

Entre las variables analizadas se encuentran:

- `track_name`: nombre de la canción.
- `artists`: artista o artistas.
- `track_genre`: género musical.
- `popularity`: popularidad de la canción.
- `duration_ms`: duración en milisegundos.
- `explicit`: indica si la canción contiene contenido explícito.
- `danceability`: capacidad de baile.
- `energy`: energía de la canción.
- `loudness`: volumen.
- `acousticness`: nivel de acústica.
- `valence`: positividad musical.
- `tempo`: ritmo en BPM.

## 3. Herramientas y librerías utilizadas

Para desarrollar el proyecto se utilizaron las siguientes herramientas:

- **Python:** lenguaje de programación utilizado para el análisis y desarrollo.
- **Pandas:** manipulación y análisis de datos.
- **Plotly Express:** creación de visualizaciones interactivas.
- **Dash:** desarrollo del dashboard interactivo.
- **Git y GitHub:** control de versiones y colaboración.

## 4. Visualizaciones desarrolladas

El dashboard contiene diez visualizaciones:

| N.º | Visualización | Descripción |
|---|---|---|
| 1 | Popularidad por género | Muestra los diez géneros con mayor popularidad promedio. |
| 2 | Distribución de popularidad | Histograma de la popularidad de las canciones. |
| 3 | Energía y capacidad de baile | Compara ambas características en pop, rock y hip-hop. |
| 4 | Popularidad por género (Boxplot) | Compara la distribución de popularidad entre géneros. |
| 5 | Distribución del tempo (Violin Plot) | Analiza la distribución del ritmo musical por género. |
| 6 | Canciones explícitas vs. no explícitas | Compara la proporción de ambos tipos de contenido. |
| 7 | Distribución acumulada de popularidad (ECDF) | Muestra el porcentaje acumulado de canciones según su popularidad. |
| 8 | Treemap de géneros musicales | Representa la cantidad de canciones registradas por género. |
| 9 | Mapa de densidad | Identifica las concentraciones de canciones según su energía y capacidad de baile. |
| 10 | Matriz de correlación | Examina las relaciones entre las variables numéricas. |

## 5. Instalación y ejecución

Para ejecutar el proyecto localmente, se deben seguir estos pasos:

**1. Clonar el repositorio**

```bash
git clone https://github.com/a01705988-a11y/Spotify-Dashboard.git
```

**2. Entrar a la carpeta del proyecto**

```bash
cd Spotify-Dashboard
```

**3. Crear un entorno virtual**

```bash
python3 -m venv .venv
```

**4. Activar el entorno virtual en macOS**

```bash
source .venv/bin/activate
```

**5. Instalar las dependencias**

```bash
pip install -r requirements.txt
```

**6. Ejecutar el dashboard**

```bash
python app.py
```

**7. Abrir el dashboard**

Ingresar en el navegador a:

http://127.0.0.1:8050/

## 6. Integrantes y distribución del trabajo

**Francesco Mosso**
- Desarrollo de la estructura inicial del dashboard.
- Implementación de las visualizaciones 1 a 5.
- Configuración inicial de Plotly y Dash.

**Jovanna Bech**
- Implementación de las visualizaciones 6 a 10.
- Integración de las nuevas gráficas al dashboard.
- Apoyo en la presentación y documentación del proyecto.

## 7. Estructura del repositorio

```text
Spotify-Dashboard/
│
├── app.py
├── train.csv
├── DASHboards_y_Plotly.ipynb
├── requirements.txt
└── README.md
```

## 8. Resultado del proyecto

El resultado es un dashboard interactivo que permite explorar diferentes características musicales de Spotify mediante diez visualizaciones.

Este proyecto facilita la interpretación de los datos y permite identificar patrones relacionados con la popularidad, los géneros musicales y las características de las canciones.
