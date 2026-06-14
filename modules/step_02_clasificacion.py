import streamlit as st
import pandas as pd

def clasificar_variables(df, umbral_cat=10):
    """
    Función personalizada que clasifica variables en numéricas y categóricas.
    Lógica inteligente: Si una variable es numérica pero tiene muy pocos valores únicos 
    (menor o igual al umbral), se considera categórica (ej. SeniorCitizen que es 0 o 1).
    """
    vars_numericas = []
    vars_categoricas = []
    
    for col in df.columns:
        # Evaluar si es numérica
        if pd.api.types.is_numeric_dtype(df[col]):
            # Evaluar cantidad de valores únicos
            if df[col].nunique() <= umbral_cat:
                vars_categoricas.append(col)
            else:
                vars_numericas.append(col)
        else:
            vars_categoricas.append(col)
            
    return vars_numericas, vars_categoricas

def show():
    st.header("Paso 2: Clasificación de variables")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    st.markdown("### 1. Función Personalizada de Clasificación")
    st.info(
        "Para el análisis de un dataset como el de Churn, no basta con mirar el tipo de dato de Pandas. "
        "Variables como `SeniorCitizen` pueden venir como enteros (`0` y `1`), pero en realidad representan "
        "categorías. \n\n"
        "Hemos creado una función personalizada que no solo revisa si es texto o número, sino que también "
        "**cuenta la cantidad de valores únicos**. Si una variable es numérica pero tiene pocos valores únicos, "
        "se asume automáticamente como categórica."
    )
    
    umbral = st.slider(
        "Ajusta el umbral (Máximo de valores únicos para que un número sea considerado categoría):", 
        min_value=2, max_value=20, value=10
    )
    
    # Uso de la función
    num_cols, cat_cols = clasificar_variables(df, umbral_cat=umbral)
    
    # Guardar en session_state para pasos posteriores (es vital para los gráficos bivariados)
    st.session_state['num_cols'] = num_cols
    st.session_state['cat_cols'] = cat_cols
    
    st.markdown("### 2. Resultados de la Clasificación (Conteo)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.success(f"📊 **Variables Numéricas ({len(num_cols)})**")
        st.dataframe(pd.DataFrame(num_cols, columns=["Nombre de Variable"]), use_container_width=True)
        
    with col2:
        st.warning(f"🏷️ **Variables Categóricas ({len(cat_cols)})**")
        st.dataframe(pd.DataFrame(cat_cols, columns=["Nombre de Variable"]), use_container_width=True)
        
    st.divider()
    
    if st.button("Continuar a Estadísticas descriptivas"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 3)
        st.session_state['paso_actual'] = "3. Estadísticas descriptivas"
        st.rerun()
