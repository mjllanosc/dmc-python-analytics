import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 5: Distribución de variables numéricas")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    # Usar las numéricas clasificadas en el paso 2 si existen
    if 'num_cols' in st.session_state and len(st.session_state['num_cols']) > 0:
        num_cols = st.session_state['num_cols']
    else:
        # Fallback si por alguna razón no pasaron por el paso 2
        num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        
    if len(num_cols) == 0:
        st.warning("No se detectaron variables numéricas en el dataset.")
        return

    st.markdown("### 1. Histogramas con Seaborn y Matplotlib")
    st.write(
        "Selecciona una variable numérica para observar su distribución a través de un Histograma "
        "y su curva de Densidad Estimada (KDE)."
    )
    
    variable = st.selectbox("Selecciona una variable numérica:", num_cols)
    
    # Creación del gráfico
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.histplot(data=df, x=variable, kde=True, color='#2e86de', ax=ax, bins=30)
    
    ax.set_title(f"Distribución de {variable}", fontsize=16, pad=15)
    ax.set_xlabel(variable, fontsize=12)
    ax.set_ylabel("Frecuencia (Conteo)", fontsize=12)
    
    # Remover bordes para que se vea más limpio y moderno
    sns.despine()
    
    # Mostrar gráfico en Streamlit
    st.pyplot(fig)
    
    st.markdown("### 2. Interpretación Visual")
    st.info(
        "👁️ **¿Qué debemos buscar en estos gráficos?**\n\n"
        "- **Simetría (Distribución Normal):** Si el gráfico tiene forma de campana centrada, los datos se distribuyen normalmente.\n"
        "- **Asimetría (Sesgo):** Si la 'cola' más larga está hacia la derecha, es asimetría positiva (los valores altos son raros pero extremos). Si está hacia la izquierda, es negativa.\n"
        "- **Bimodalidad:** Si observas dos o más 'picos' (montañas) grandes, podría significar que existen dos grupos subyacentes distintos mezclados en los datos.\n"
        "- **Valores atípicos (Outliers):** Barras pequeñas y aisladas muy a la derecha o muy a la izquierda pueden indicar la presencia de outliers."
    )
    
    st.divider()
    
    if st.button("Continuar a Análisis categóricas"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 6)
        st.session_state['paso_actual'] = "6. Análisis categóricas"
        st.rerun()
