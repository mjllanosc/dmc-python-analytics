import streamlit as st
import pandas as pd
import io

def show():
    st.header("Paso 1: Información general del dataset")
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    st.markdown("### 1. Resumen técnico (`df.info()`)")
    st.info("A continuación se muestra la salida estándar del método `info()` de Pandas, que detalla la cantidad de registros, columnas, tipos de datos y el uso de memoria.")
    
    # Capturar la salida de df.info()
    buffer = io.StringIO()
    df.info(buf=buffer)
    info_str = buffer.getvalue()
    st.text(info_str)
    
    st.markdown("### 2. Tipos de datos y Conteo de Nulos")
    st.write("Tabla resumen con el tipo de dato, la cantidad de valores nulos (faltantes) y su porcentaje respecto al total para cada variable.")
    
    # Crear un DataFrame resumen más visual
    resumen_df = pd.DataFrame({
        'Tipo de Dato': df.dtypes.astype(str),
        'Valores Nulos': df.isnull().sum(),
        '% de Nulos': (df.isnull().sum() / len(df) * 100).round(2).astype(str) + ' %'
    })
    
    st.dataframe(resumen_df, use_container_width=True)
    
    st.divider()
    
    if st.button("Continuar a Clasificación de variables"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 2)
        st.session_state['paso_actual'] = "2. Clasificación de variables"
        st.rerun()
