import streamlit as st
import pandas as pd

def show():
    st.header("Paso 3: Estadísticas descriptivas")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    st.markdown("### 1. Resumen Estadístico (`df.describe()`)")
    st.write("A continuación se presentan las estadísticas descriptivas para las variables numéricas del dataset.")
    
    # Mostrar el describe solo para numéricas, pero usando las variables que clasificamos en el paso 2 si existen
    if 'num_cols' in st.session_state and len(st.session_state['num_cols']) > 0:
        num_cols = st.session_state['num_cols']
        st.dataframe(df[num_cols].describe(), use_container_width=True)
    else:
        st.dataframe(df.describe(), use_container_width=True)
        
    st.markdown("### 2. Interpretación Básica")
    
    st.info(
        "💡 **Guía de interpretación de los resultados:**\n\n"
        "- **Media (mean):** Es el promedio de los datos. Sin embargo, puede verse muy afectada por valores extremos (outliers).\n"
        "- **Mediana (50%):** Es el valor central que divide los datos en dos mitades iguales. Si la media y la mediana son muy diferentes, es un indicador fuerte de que la distribución está sesgada (asimétrica).\n"
        "- **Dispersión (std):** La desviación estándar mide qué tan alejados están los datos respecto a la media. Un valor alto indica que los datos están muy dispersos.\n"
        "- **Rangos (min, max):** Ayudan a identificar valores atípicos o errores de digitación (por ejemplo, si encontramos una edad de 200 años o cargos mensuales negativos)."
    )
    
    st.divider()
    
    if st.button("Continuar a Análisis de valores faltantes"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 4)
        st.session_state['paso_actual'] = "4. Análisis de valores faltantes"
        st.rerun()
