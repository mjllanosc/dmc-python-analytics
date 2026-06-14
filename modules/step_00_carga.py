import streamlit as st
import pandas as pd

def show():
    st.header("Paso 0: Carga del dataset")
    
    # Si ya hay un df en sesión, mostramos la info directamente para que no se pierda al navegar
    if 'df' in st.session_state:
        st.success("¡Archivo cargado en memoria correctamente!")
        df = st.session_state['df']
        
        st.markdown("### Dimensiones del Dataset")
        st.write(f"El dataset contiene **{df.shape[0]}** filas y **{df.shape[1]}** columnas.")
        
        st.markdown("### Vista Previa (Top 5 filas)")
        st.dataframe(df.head(5))
        
        st.divider()
        
        if st.button("Continuar a Información general"):
            st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 1)
            st.session_state['paso_actual'] = "1. Información general"
            st.rerun()
            
        if st.button("Subir otro archivo", type="secondary"):
            del st.session_state['df']
            st.rerun()
            
    else:
        st.write("Sube el dataset `TelcoCustomerChurn.csv` para comenzar el análisis.")
        archivo = st.file_uploader("Elige un archivo CSV", type=["csv"])
        
        if archivo is not None:
            try:
                df = pd.read_csv(archivo)
                st.session_state['df'] = df
                st.rerun()  # Recargamos la página para que entre al condicional de arriba
            except Exception as e:
                st.error(f"Error al cargar el archivo: {e}")
