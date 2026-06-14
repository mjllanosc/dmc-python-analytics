import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 8: Análisis bivariado (Categórico vs Categórico)")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    if 'cat_cols' in st.session_state and len(st.session_state['cat_cols']) > 1:
        cat_cols = st.session_state['cat_cols']
    else:
        cat_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
        
    cat_cols = sorted(cat_cols, key=str.lower)

    if len(cat_cols) < 2:
        st.warning("Se necesitan al menos dos variables categóricas en el dataset para este paso.")
        return

    st.write(
        "Aquí cruzamos dos variables categóricas para observar cómo interactúan. Es ideal para ver "
        "la distribución del **Churn** dentro de diferentes segmentos como tipos de contrato, servicios de internet, etc."
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        default_cat1 = cat_cols.index("Contract") if "Contract" in cat_cols else 0
        var_cat1 = st.selectbox("Variable Categórica 1 (Eje X):", cat_cols, index=default_cat1)
        
    with col2:
        # Prevenir que se seleccione la misma por defecto
        default_cat2 = cat_cols.index("Churn") if "Churn" in cat_cols else 1
        var_cat2 = st.selectbox("Variable Categórica 2 (Agrupación / Hue):", cat_cols, index=default_cat2)

    st.markdown("---")
    
    col_chart, col_stats = st.columns([2, 1])
    
    with col_chart:
        st.markdown("#### Gráfico de Barras Agrupadas")
        
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Crear countplot con hue
        sns.countplot(
            data=df, 
            x=var_cat1, 
            hue=var_cat2, 
            palette="Set1", 
            ax=ax
        )
        
        ax.set_title(f"Distribución de {var_cat1} agrupado por {var_cat2}", fontsize=14, pad=15)
        ax.set_xlabel(var_cat1, fontsize=12)
        ax.set_ylabel("Conteo", fontsize=12)
        
        sns.despine()
        st.pyplot(fig)
        
    with col_stats:
        st.markdown("#### Tabla de Contingencia")
        st.write("Frecuencias cruzadas entre ambas variables:")
        
        # Calcular tabla cruzada
        crosstab = pd.crosstab(df[var_cat1], df[var_cat2])
        st.dataframe(crosstab, use_container_width=True)
        
        st.info(
            "💡 **Sugerencias de Análisis:**\n\n"
            "- **`Contract` vs `Churn`:** Podrás notar que la mayoría de los clientes que abandonan tienen contratos mes a mes (Month-to-month).\n"
            "- **`InternetService` vs `Churn`:** Revisa si los usuarios de Fibra Óptica (Fiber optic) presentan tasas de abandono inusualmente altas respecto a los de DSL o a los que no tienen internet."
        )

    st.divider()
    
    if st.button("Continuar a Parámetros"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 9)
        st.session_state['paso_actual'] = "9. Parámetros"
        st.rerun()
