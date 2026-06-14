import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 6: Análisis de variables categóricas")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    # Usar las categóricas clasificadas en el paso 2 si existen
    if 'cat_cols' in st.session_state and len(st.session_state['cat_cols']) > 0:
        cat_cols = st.session_state['cat_cols']
    else:
        # Fallback si por alguna razón no pasaron por el paso 2
        cat_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
        
    if len(cat_cols) == 0:
        st.warning("No se detectaron variables categóricas en el dataset.")
        return

    st.write(
        "Selecciona una variable categórica para visualizar su distribución. Se mostrará "
        "el conteo absoluto, la proporción (porcentaje) y su respectivo gráfico de barras."
    )
    
    variable = st.selectbox("Selecciona una variable categórica:", cat_cols)
    
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.markdown("#### Tabla de Frecuencias")
        
        # Calcular conteo absoluto y proporción
        conteo = df[variable].value_counts()
        proporcion = df[variable].value_counts(normalize=True) * 100
        
        # Unir en un dataframe de resumen
        resumen_cat = pd.DataFrame({
            'Conteo (Absoluto)': conteo,
            'Proporción (%)': proporcion.round(2).astype(str) + ' %'
        })
        
        st.dataframe(resumen_cat, use_container_width=True)
        
        # Breve interpretación automática
        st.info(
            f"💡 **Nota:** La categoría más frecuente es **'{conteo.index[0]}'** "
            f"con **{conteo.iloc[0]}** registros."
        )

    with col2:
        st.markdown("#### Gráfico de Barras")
        
        fig, ax = plt.subplots(figsize=(8, 5))
        
        # Paleta de colores atractiva
        sns.countplot(
            data=df, 
            y=variable, 
            order=df[variable].value_counts().index, 
            palette="viridis", 
            ax=ax
        )
        
        ax.set_title(f"Distribución de {variable}", fontsize=14, pad=10)
        ax.set_xlabel("Conteo", fontsize=11)
        ax.set_ylabel(variable, fontsize=11)
        
        sns.despine()
        
        st.pyplot(fig)
        
    st.divider()
    
    if st.button("Continuar a Bivariado (num vs cat)"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 7)
        st.session_state['paso_actual'] = "7. Bivariado (num vs cat)"
        st.rerun()
