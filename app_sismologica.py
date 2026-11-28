import streamlit as st
import requests
import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
import io

#Ideas propuestas
#inicio y filtros(periodos de analisis estandar y un apartado interactivo del usuario)
#Datos y estadisticas (enfocado en la region de datos como media, maximo, minimo, desviacion estandar, etc. podria tambien incluir un apartado interactivo por region o zona)
#comparacion de periodos (comparacion de datos con respecto a fechas)
#mapa interactivo (mapa de calor o mapa de puntos con la ubicacion de los sismos y su magnitud)
#explorador (que el usuario pueda buscar lo que el necesite y pueda filtrar por fecha, magnitud, profundidad, etc. y que pueda descargar los datos en un archivo csv o excel)
#ranking (ranking de los sismos por magnitud, profundidad, etc. y que pueda filtrar por fecha, region, etc.)
#ubicador (a diferencia del explorador, este el usuario puede colocar un punto y que el sistema le indique los sismos que se encuentran en un radio determinado de ese punto y que pueda filtrar por fecha, magnitud, profundidad, etc.(podria descargar los datos en un archivo csv o excel))

#cargar los datos
@st.cache_data
def load_data(fecha_inicio, fecha_fin):

    #url que vamos a usar
    url = (
        "https://earthquake.usgs.gov/fdsnws/event/1/query"
        f"?format=geojson"
        f"&starttime={fecha_inicio}" #para que el usuario pueda elegir la fecha que requiere en el uso interactivo
        f"&endtime={fecha_fin}"
        "&minlatitude=-56"  #al ser una url de EEUU necesita la ubicacion que vamos a usar 
        "&maxlatitude=-17"
        "&minlongitude=-76"
        "&maxlongitude=-66")

    #asegurar que cargo correctamente
    try:
        response = requests.get(url)

        #si tiene un error anuncia
        if response.status_code != 200:
            st.error("Error al conectar con la API")
            return None

        #registra los datos
        datos = response.json()

    except Exception:
        return None

    registros = []  #lista vacia de datos que necesitamos

    #"fearures" es el termino de datos que necesitamos
    for sismo in datos["features"]:
        #extraemos todos los datos

        #diccionario de los datos que necesitamos
        registros.append({
            "magnitud": sismo["properties"]["mag"],
            "lugar": sismo["properties"]["place"],
            "fecha": sismo["properties"]["time"],
            "longitud": sismo["geometry"]["coordinates"][0],
            "latitud": sismo["geometry"]["coordinates"][1],
            "profundidad": sismo["geometry"]["coordinates"][2]
        })

    #lo convertimos en un dataframe para mejor uso
    df = pd.DataFrame(registros)

    #la fecha esta en unix timestamp asi que lo transformamos
    df["fecha"] = pd.to_datetime(df["fecha"], unit="ms")

    return df

#nombrar la pagina
st.set_page_config( page_title = "Buscador Sismológico" , layout="wide" )

#titular la interfas
st.title("Explorador Sísmico Chile")

#vamos a ingresar la seleccion de fecha a un costado para que no se pierda durante la exploracion de datos
st.sidebar.header("Parámetros de búsqueda")
#vamos a necesitar que el usuario ingrese la fecha que requiere antes que se mueba por la pagina
st.sidebar.write("Ingrese el rango de fechas que desea buscar:")
fecha_inicio = st.sidebar.date_input("Fecha inicial")
fecha_fin = st.sidebar.date_input("Fecha final")

#ingresar un boton para que carguen los datos
if st.sidebar.button("Ingresar datos"):

    st.session_state.df = load_data(fecha_inicio , fecha_fin)

#con las ideas previas, seleccion de las 5 pestañas presentes
#1 los datos generales de la fecha ingesada
#2 Comparar fechas estre el tiempo seleccionado
#3 Mapa en donde la persona puede ubicar la informacion de forma visual
#4 Explorador en donde la persona puede buscar eventos espesificos de los datos y descargarlos
#5 Analisis en dos partes, donde el usuario puede buscar un area y aparecen los rankins de ella
tab1, tab2, tab3, tab4, tab5 = st.tabs(["Datos Registrados",
                                        "comparación Temporal",
                                        "Mapa Interactivo",
                                        "Explorador",
                                        "Ubicador y Ranking"])

if "df" in st.session_state:
    df = st.session_state.df
else:
    df = None

def clasificar_zonas(latitud):
    if latitud >= -26:
        return "Norte Grande"

    elif latitud >= -33:
        return "Norte Chico"

    elif latitud >= -38:
        return "Zona Central"

    elif latitud >= -43:
        return "Zona Sur"

    else:
        return "Zona Austral"



with tab1:
    st.header("Datos Generales")

    if df is not None:
        #tabla de registros
        #resumen estadistico
        #filto por zona

        st.subheader("Tabla de Datos Registrados")

        df["zona"] = df["latitud"].apply(clasificar_zonas)
        zonas = ["Todas"] + list(df["zona"].unique())
        zona_seleccionada = st.selectbox("Seleccione una zona",zonas)

        if zona_seleccionada == "Todas":
            df_filtrado = df
        else:
            df_filtrado = df[df["zona"] == zona_seleccionada]

        st.dataframe(df_filtrado)

        st.subheader("Estadísticas Registradas")
        st.metric("Total de Sismos:", len(df_filtrado))
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Magnitud Promedio:", round(df_filtrado["magnitud"].mean(), 2))
        with col2:
            st.metric("Magnitud Máxima:", df_filtrado["magnitud"].max())
        with col3:
            st.metric("Magnitud Mínima:", df_filtrado["magnitud"].min())

        col4, col5, col6 = st.columns(3)

        with col4:
            st.metric("Profundidad Promedio:", round(df_filtrado["profundidad"].mean(), 3))
        with col5:
            st.metric("Profundidad Máxima:", df_filtrado["profundidad"].max())
        with col6:
            st.metric("Profundidad Mínima:", df_filtrado["profundidad"].min())

    else:
        st.warning("Ingrese un rango de fechas")

with tab2:
    st.header("Comparación")

    #comparacion entre periodos
    st.subheader("")

    #evolucion temporal
    st.subheader("")

with tab3:
    st.header("Mapa")

    #mapa de puntos
    st.subheader("")

    #mapa de calor
    st.subheader("")

    #informacion visual
    st.subheader("")

with tab4:
    st.header("Explorador")

    #busqueda detallada
    st.subheader("")

    #filtros avanzados
    st.subheader("")

    #descargas
    st.subheader("")

with tab5:
    st.header("Análisis regional")
