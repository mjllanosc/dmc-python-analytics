import streamlit as st
import pandas as pd

def show():
    st.header("Paso 4: Análisis de valores faltantes")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    st.markdown("### 1. Conteo de Valores Faltantes")
    
    # Obtener serie de nulos y filtrar los que son mayores a 0
    faltantes = df.isnull().sum()
    faltantes_cols = faltantes[faltantes > 0].sort_values(ascending=False)
    
    if len(faltantes_cols) == 0:
        st.success("🎉 ¡Excelente! No se encontraron valores nulos explícitos (NA/NaN) en este dataset.")
        st.info(
            "⚠️ **Ojo:** A veces los valores faltantes están ocultos como espacios en blanco (`' '`), "
            "ceros (`0`), o valores de texto como `'Unknown'`. Siempre es bueno verificar distribuciones más adelante."
        )
    else:
        st.warning(f"Se encontraron valores nulos en {len(faltantes_cols)} columna(s).")
        
        # Crear dataframe de resumen
        resumen_faltantes = pd.DataFrame({
            'Valores Nulos': faltantes_cols,
            '% del Total': (faltantes_cols / len(df) * 100).round(2).astype(str) + ' %'
        })
        
        col1, col2 = st.columns([1, 1.5])
        
        with col1:
            st.dataframe(resumen_faltantes, use_container_width=True)
            
        with col2:
            st.markdown("#### Visualización de nulos")
            st.bar_chart(faltantes_cols)
            
        st.markdown("### 2. Tratamiento de Valores Faltantes")
        st.write("Selecciona una estrategia para tratar los valores faltantes en este dataset:")
        
        estrategia = st.selectbox(
            "Estrategia de Imputación/Eliminación:",
            ["Selecciona una opción...", 
             "Eliminar filas con valores nulos", 
             "Imputar con Media (Numéricas) y Moda (Categóricas)"]
        )
        
        if st.button("Aplicar Estrategia", type="primary"):
            if estrategia == "Selecciona una opción...":
                st.error("Por favor, selecciona una estrategia válida.")
            elif estrategia == "Eliminar filas con valores nulos":
                df_clean = df.dropna()
                st.session_state['df'] = df_clean
                st.success(f"Filas eliminadas. El dataset ahora tiene {df_clean.shape[0]} filas.")
                st.rerun()
            elif estrategia == "Imputar con Media (Numéricas) y Moda (Categóricas)":
                df_clean = df.copy()
                for col in faltantes_cols.index:
                    if pd.api.types.is_numeric_dtype(df_clean[col]):
                        df_clean[col] = df_clean[col].fillna(df_clean[col].mean())
                    else:
                        df_clean[col] = df_clean[col].fillna(df_clean[col].mode()[0])
                st.session_state['df'] = df_clean
                st.success("Valores imputados exitosamente.")
                st.rerun()

    st.markdown("### 3. Discusión y Estrategias")
    st.write(
        "El tratamiento de valores faltantes es crucial porque la gran mayoría de algoritmos matemáticos y "
        "de Machine Learning fallan si hay datos en blanco."
    )
    st.markdown(
        "- **Eliminación (Drop):** Si los nulos representan un porcentaje muy pequeño del dataset (ej. < 5%), "
        "suele ser seguro simplemente eliminar esas filas.\n"
        "- **Imputación Simple:** Rellenar el espacio vacío usando la **Media/Mediana** (si la variable es numérica) "
        "o la **Moda/Valor más frecuente** (si es categórica).\n"
        "- **Imputación Predictiva:** Usar un modelo algorítmico para adivinar el valor en base a las otras variables."
    )
    
    st.divider()
    
    if st.button("Continuar a Distribución numéricas"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 5)
        st.session_state['paso_actual'] = "5. Distribución numéricas"
        st.rerun()
