from dash import Dash, html, dcc, Input, Output
import plotly.express as px
import pandas as pd

df = pd.read_csv('train.csv')

monocromatica = ['#C9F4D7', '#75DB98', '#1DB954',
                 '#14833B', '#0B4622']

complementaria = ['#1DB954', '#B91D82']

triadica = ['#1DB954', '#541DB9', '#B9541D']

divergente = ['#B91D82', '#E5A4CE', '#F5F5F5',
              '#75DB98', '#14833B']

generos = ['pop', 'rock', 'hip-hop']

colores_generos = dict(zip(generos, triadica))

df_generos = df[df['track_genre'].isin(generos)].copy()

df_generos['duration_min'] = df_generos['duration_ms'] / 60000
etiquetas = {
    'track_name': 'Canción',
    'artists': 'Artista(s)',
    'track_genre': 'Género musical',
    'popularity': 'Popularidad (0–100)',
    'duration_min': 'Duración (min)',
    'explicit': 'Contenido',
    'danceability': 'Capacidad de baile',
    'energy': 'Energía',
    'loudness': 'Volumen (dB)',
    'acousticness': 'Acústica',
    'valence': 'Positividad musical',
    'tempo': 'Ritmo (BPM)',
    'registros': 'Registros'
}

px.defaults.template = 'plotly_dark'

app = Dash(__name__)


app.layout = html.Div(className='main-container', children=[

    # Encabezado
    html.Div(className='header', children=[

        html.Div(
            'SPOTIFY ANALYTICS',
            className='logo'
        ),

        html.H1(
            'Explora la música',
            className='main-title'
        ),

        html.P(
            'Dashboard interactivo de análisis musical '
            'y popularidad de Spotify.',
            className='subtitle'
        ),

        # Integrantes en renglones separados
        html.Div(
            [
                html.P(
                    'Integrantes:',
                    className='integrantes-titulo'
                ),
                html.P(
                    'Jovanna Bech',
                    className='integrante'
                ),
                html.P(
                    'Francesco Mosso',
                    className='integrante'
                )
            ],
            className='integrantes'
        )

    ]),

    # Selector
    html.Div(className='selector-card', children=[

        html.H3(
            'Selecciona una visualización',
            className='section-title'
        ),

        # Dropdown con las 10 opciones originales
        dcc.Dropdown(
            id='selector-grafica',
            className='dropdown-dark',
            options=[
                {'label': '1. Popularidad por género', 'value': 'grafica1'},
                {'label': '2. Distribución de popularidad', 'value': 'grafica2'},
                {'label': '3. Energia y capacidad de baile', 'value': 'grafica3'},
                {'label': '4. Popularidad por género (Boxplot)', 'value': 'grafica4'},
                {'label': '5. Distribucion del tempo', 'value': 'grafica5'},
                {'label': '6. Canciones explícitas vs no explícitas', 'value': 'grafica6'},
                {'label': '7. Distribución acumulada de popularidad', 'value': 'grafica7'},
                {'label': '8. Cantidad de canciones por género', 'value': 'grafica8'},
                {'label': '9. Densidad entre energía y capacidad de baile', 'value': 'grafica9'},
                {'label': '10. Matriz de correlación', 'value': 'grafica10'}
            ],
            value='grafica1',
            clearable=False
        )

    ]),

    # Gráfica
    html.Div(className='chart-card', children=[

        dcc.Graph(
            id='grafica',
            config={
                'displayModeBar': True,
                'displaylogo': False
            }
        )

    ]),

    # Descripción
    html.Div(
        dcc.Markdown(id='descripcion'),
        className='description-card'
    ),

    # Pie de página
    html.Div(
        'Proyecto académico | Visualización de datos '
        'con Dash y Plotly',
        className='footer'
    )

])

@app.callback(
    Output('grafica', 'figure'),
    Output('descripcion', 'children'),
    Input('selector-grafica', 'value')
)

def actualizar_grafica(seleccion):

    # Gráfica 1: Barras horizontales

    if seleccion == 'grafica1':

        top_generos = df.groupby(
            'track_genre', as_index=False
        )['popularity'].mean()

        top_generos = top_generos.nlargest(
            10, 'popularity'
        ).sort_values('popularity')

        fig = px.bar(
            top_generos,
            x='popularity',
            y='track_genre',
            orientation='h',
            color='popularity',
            color_continuous_scale=monocromatica,
            text_auto='.2f',
            labels=etiquetas,
            title='Pop-film lidera la popularidad promedio'
        )

        fig.update_layout(
            xaxis_title='Popularidad promedio',
            coloraxis_showscale=False
        )

        descripcion = """
        ### Interpretación

        Se muestran los diez géneros musicales con mayor
        popularidad promedio.

        **Conclusión:** Pop-film tiene el promedio más alto
        (59.08), seguido de K-pop (56.55) y Chill (53.67).
        Estos resultados corresponden al dataset analizado.
        """

    # Gráfica 2: Histograma con rug

    elif seleccion == 'grafica2':

        muestra = df.sample(n=3000, random_state=42)
        prom = muestra['popularity'].mean()

        fig = px.histogram(
            muestra,
            x='popularity',
            nbins=20,
            marginal='rug',
            hover_name='track_name',
            hover_data=['artists', 'track_genre'],
            color_discrete_sequence=[monocromatica[2]],
            labels=etiquetas,
            title='La popularidad de 70 o más es poco frecuente'
        )

        fig.add_vline(
            x=prom,
            line_dash='dash',
            line_color='gray',
            annotation_text=f'Promedio: {prom:.1f}',
            annotation_position='top right'
        )

        fig.update_layout(yaxis_title='Registros')

        descripcion = """
        ### Interpretación

        Se muestra la distribución de popularidad de una
        muestra de 3,000 registros, incluyendo un rug y
        una línea de referencia del promedio.

        **Conclusión:** La popularidad promedio de la
        muestra es de 33.1 y solamente el 4.47% de los
        registros tiene una popularidad de 70 o más.
        """

    elif seleccion == 'grafica3':

        fig = px.scatter(
            df,
            x='danceability',
            y='energy',
            color='track_genre',
            color_discrete_map=colores_generos,
            category_orders={'track_genre': generos},
            hover_name='track_name',
            hover_data=['artists', 'popularity'],
            opacity=0.6,
            labels=etiquetas,
            title= 'Hip-hop destaca por su capacidad de baile'
        )
        descripcion = """
    ### Interpretación

Cada punto representa un registro de pop, rock o hip-hop.
La paleta triádica permite diferenciar los géneros musicales.

**Conclusión:** Hip-hop tiene una capacidad de baile promedio
de 0.736, frente a 0.627 de pop y 0.539 de rock. Sin embargo,
existe superposición entre los tres géneros.
        """

    # Gráfica 4: Boxplot

    elif seleccion == 'grafica4':

        fig = px.box(
            df_generos,
            x='track_genre',
            y='popularity',
            color='track_genre',
            color_discrete_map=colores_generos,
            category_orders={'track_genre': generos},
            points='outliers',
            hover_name='track_name',
            labels=etiquetas,
            title='Pop presenta la mediana de popularidad más alta'
        )

        fig.update_layout(showlegend=False)

        descripcion = """
### Interpretación

Se muestran las medianas, cuartiles y valores atípicos
de la popularidad de los tres géneros seleccionados.

**Conclusión:** Pop tiene una mediana de popularidad de 66,
hip-hop de 58 y rock de 0. Al menos la mitad de los registros
de rock tiene popularidad cero dentro del dataset analizado.
        """

    # Gráfica 5: Violín

    elif seleccion == 'grafica5':

        df_tempo = df_generos[df_generos['tempo'] > 0]

        fig = px.violin(
            df_tempo,
            x='track_genre',
            y='tempo',
            color='track_genre',
            color_discrete_map=colores_generos,
            category_orders={'track_genre': generos},
            box=True,
            points='outliers',
            hover_name='track_name',
            hover_data=['artists'],
            labels=etiquetas,
            title='Rock tiene un tempo mediano mayor que pop e hip-hop'
        )

        fig.update_layout(showlegend=False)

        descripcion = """
### Interpretación

Se muestra la distribución del ritmo en BPM de los tres
géneros musicales. El ancho del violín representa la
densidad de los datos.

**Conclusión:** Rock tiene un tempo mediano cercano a
125 BPM, pop a 118 BPM y hip-hop a 108 BPM. Aunque rock
tiende a presentar un ritmo más rápido, las distribuciones
se superponen considerablemente.
        """
        

    # Gráfica 6: Dona de canciones explícitas y no explícitas
    elif seleccion == 'grafica6':

        df_explicit = df.copy()
        df_explicit['tipo_contenido'] = (
            df_explicit['explicit']
            .astype(str)
            .str.lower()
            .map({'true': 'Explícitas', 'false': 'No explícitas'})
        )

        conteo = df_explicit['tipo_contenido'].value_counts().reset_index()
        conteo.columns = ['tipo_contenido', 'cantidad']

        fig = px.pie(
            conteo,
            names='tipo_contenido',
            values='cantidad',
            hole=0.5,
            color='tipo_contenido',
            color_discrete_map={
                'Explícitas': '#B91D82',
                'No explícitas': '#1DB954'
            },
            title='Proporción de canciones explícitas y no explícitas'
        )

        fig.update_traces(textinfo='percent+label')

        descripcion = """
### Interpretación

El gráfico muestra la proporción de canciones explícitas
y no explícitas dentro del conjunto de datos.

**Conclusión:** Permite identificar qué tipo de contenido
predomina en las canciones analizadas.
        """

    # Gráfica 7: Distribución acumulada de popularidad
    elif seleccion == 'grafica7':

        fig = px.ecdf(
            df,
            x='popularity',
            labels=etiquetas,
            title='Distribución acumulada de popularidad'
        )

        fig.update_traces(
            line_color='#1DB954',
            line_width=3
        )

        descripcion = """
### Interpretación

La gráfica muestra el porcentaje acumulado de canciones
que tienen una popularidad igual o menor a cada valor.

**Conclusión:** Permite observar cómo se distribuyen
los niveles de popularidad de las canciones.
        """

    # Gráfica 8: Treemap de canciones por género
    elif seleccion == 'grafica8':

        conteo_generos = (
            df.groupby('track_genre')
            .size()
            .reset_index(name='registros')
        )

        fig = px.treemap(
            conteo_generos,
            path=['track_genre'],
            values='registros',
            color='registros',
            color_continuous_scale='Greens',
            labels=etiquetas,
            title='Cantidad de canciones por género musical'
        )

        descripcion = """
### Interpretación

Cada rectángulo representa un género musical.
El tamaño de cada área depende de la cantidad de canciones
registradas en ese género.

**Conclusión:** Los rectángulos más grandes representan
los géneros con mayor cantidad de registros.
        """

    # Gráfica 9: Mapa de densidad
    elif seleccion == 'grafica9':

        fig = px.density_heatmap(
            df,
            x='danceability',
            y='energy',
            nbinsx=30,
            nbinsy=30,
            color_continuous_scale='Greens',
            labels=etiquetas,
            title='Densidad entre energía y capacidad de baile'
        )

        descripcion = """
### Interpretación

El mapa de densidad muestra dónde se concentra la mayor
cantidad de canciones según su energía y capacidad de baile.

**Conclusión:** Las zonas más intensas representan
combinaciones de características musicales más frecuentes.
        """

    # Gráfica 10: Matriz de correlación
    elif seleccion == 'grafica10':

        variables_numericas = (
            df.select_dtypes(include='number')
            .drop(columns=['Unnamed: 0'], errors='ignore')
        )

        correlaciones = variables_numericas.corr()

        fig = px.imshow(
            correlaciones,
            text_auto='.2f',
            color_continuous_scale='RdBu_r',
            zmin=-1,
            zmax=1,
            aspect='auto',
            title='Matriz de correlación de variables numéricas'
        )

        descripcion = """
### Interpretación

La matriz muestra la relación entre las variables numéricas
del conjunto de datos.

Los valores cercanos a 1 indican correlación positiva,
los cercanos a -1 indican correlación negativa y los cercanos
a 0 indican poca correlación lineal.

**Conclusión:** Permite identificar qué características
musicales tienen relaciones entre sí.
        """

    return fig, descripcion

if __name__ == '__main__':
    app.run(debug=True)
