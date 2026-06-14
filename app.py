import streamlit as st
import pandas as pd
import numpy as np

# Importar los módulos de los pasos
from modules import (
    step_00_carga, 
    step_01_info, 
    step_02_clasificacion, 
    step_03_estadisticas, 
    step_04_faltantes, 
    step_05_dist_num, 
    step_06_analisis_cat, 
    step_07_biv_num_cat, 
    step_08_biv_cat_cat, 
    step_09_parametros, 
    step_10_hallazgos
)

def main():
    st.set_page_config(page_title="DMC Python Analytics", layout="wide")
    
    # Inicializar estado de progreso
    if 'paso_maximo' not in st.session_state:
        st.session_state['paso_maximo'] = 0
    if 'paso_actual' not in st.session_state:
        st.session_state['paso_actual'] = "Home"

    # Nombres de los pasos en el menú
    pasos = [
        "Home",
        "0. Carga del dataset",
        "1. Información general",
        "2. Clasificación de variables",
        "3. Estadísticas descriptivas",
        "4. Análisis de valores faltantes",
        "5. Distribución numéricas",
        "6. Análisis categóricas",
        "7. Bivariado (num vs cat)",
        "8. Bivariado (cat vs cat)",
        "9. Parámetros",
        "10. Hallazgos clave"
    ]
    
    st.sidebar.title("DMC Python Analytics")
    st.sidebar.markdown("### Navegación EDA")
    
    # Menú lateral iterando por los pasos y determinando el estado (Bloqueado, Actual, Completado)
    for i, paso in enumerate(pasos):
        paso_num = i - 1 
        
        if paso == "Home":
            icono = "🏠"
            deshabilitado = False
        else:
            if paso_num < st.session_state['paso_maximo']:
                icono = "✅" # Completado
                deshabilitado = False
            elif paso_num == st.session_state['paso_maximo']:
                icono = "🟢" # Actual/Disponible
                deshabilitado = False
            else:
                icono = "🔒" # Bloqueado
                deshabilitado = True
                
        # Mostrar botón en sidebar
        if st.sidebar.button(f"{icono} {paso}", disabled=deshabilitado, use_container_width=True):
            st.session_state['paso_actual'] = paso
            st.rerun()

    st.sidebar.divider()
    if st.sidebar.button("Reiniciar Progreso", type="secondary", use_container_width=True):
        st.session_state['paso_maximo'] = 0
        st.session_state['paso_actual'] = "Home"
        if 'df' in st.session_state:
            del st.session_state['df']
        st.rerun()

    # Mostrar contenido según el paso_actual
    seleccion = st.session_state['paso_actual']
    
    if seleccion == "Home":
        mostrar_home()
    elif seleccion == "0. Carga del dataset":
        step_00_carga.show()
    elif seleccion == "1. Información general":
        step_01_info.show()
    elif seleccion == "2. Clasificación de variables":
        step_02_clasificacion.show()
    elif seleccion == "3. Estadísticas descriptivas":
        step_03_estadisticas.show()
    elif seleccion == "4. Análisis de valores faltantes":
        step_04_faltantes.show()
    elif seleccion == "5. Distribución numéricas":
        step_05_dist_num.show()
    elif seleccion == "6. Análisis categóricas":
        step_06_analisis_cat.show()
    elif seleccion == "7. Bivariado (num vs cat)":
        step_07_biv_num_cat.show()
    elif seleccion == "8. Bivariado (cat vs cat)":
        step_08_biv_cat_cat.show()
    elif seleccion == "9. Parámetros":
        step_09_parametros.show()
    elif seleccion == "10. Hallazgos clave":
        step_10_hallazgos.show()


def mostrar_home():
    st.title("Proyecto Aplicado: DMC Python Analytics")
    
    # Logo
    try:
        st.image("resources/logo_dmc_institute.png", width=300)
    except:
        pass # Por si no existe
    
    st.divider()
    
    st.markdown("### 👨‍🎓 Información del Estudiante")
    
    col_img, col_info = st.columns([1, 2])
    
    with col_img:
        try:
            st.image("resources/mjllanos.png", width=200)
        except:
            pass
            
    with col_info:
        st.write("**Nombre Completo:** Merwin Johel Llanos Cueva")
        st.write("**Módulo:** Python Analytics")
        st.write("**Año:** 2026")
        st.write("**Repositorio:** [GitHub - dmc-python-analytics](https://github.com/mjllanosc/dmc-python-analytics)")
        
        st.markdown("#### Sobre mí")
        st.write("Soy una persona muy curiosa en la tecnología y las novedades, siempre dispuesta a explorar nuevas herramientas y enfoques.\nMe apasiona aprender continuamente y aplicar estos conocimientos en proyectos prácticos e innovadores.")
    
    st.divider()
    
    st.markdown("### 🎯 Descripción del proyecto")
    st.info(
        "Este caso de estudio es desarrollado como un proyecto aplicado, cuyo entregable principal "
        "es una aplicación interactiva construida en Python utilizando Streamlit, orientada al "
        "Análisis Exploratorio de Datos (EDA) del dataset **TelcoCustomerChurn.csv**.\n\n"
        "El objetivo **NO** es construir modelos predictivos de churn, sino analizar, limpiar, "
        "transformar y visualizar los datos para identificar patrones asociados a la fuga de clientes, "
        "aplicando de manera integrada los conceptos y conocimientos adquiridos a lo largo de la especialización."
    )
    
    st.markdown("### 🛠️ Tecnologías Utilizadas")
    st.markdown("- 🐍 Python\n- 🎈 Streamlit\n- 🐼 Pandas\n- 🔢 NumPy\n- 📊 Matplotlib\n- 🌊 Seaborn\n- 📈 Plotly Express")
    
    st.divider()
    
    if st.button("🚀 Comenzar Análisis (Ir al Paso 0)", type="primary"):
        st.session_state['paso_actual'] = "0. Carga del dataset"
        st.rerun()

if __name__ == "__main__":
    main()
