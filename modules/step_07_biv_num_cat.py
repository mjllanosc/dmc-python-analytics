import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 7: Análisis bivariado (Numérico vs Categórico)")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    if 'num_cols' in st.session_state and 'cat_cols' in st.session_state:
        num_cols = st.session_state['num_cols']
        cat_cols = st.session_state['cat_cols']
    else:
        num_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
        cat_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
        
    num_cols = sorted(num_cols, key=str.lower)
    cat_cols = sorted(cat_cols, key=str.lower)

    if len(num_cols) == 0 or len(cat_cols) == 0:
        st.warning("Se necesita al menos una variable numérica y una categórica para este paso.")
        return

    st.write(
        "Aquí analizamos cómo se distribuye una variable numérica dentro de cada grupo "
        "de una variable categórica. Esto es fundamental para entender qué factores "
        "(ej. Cargos Mensuales, Antigüedad) impactan en variables clave como el **Churn** (Fuga)."
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Intentar poner 'Churn' por defecto si existe
        default_cat = cat_cols.index("Churn") if "Churn" in cat_cols else 0
        var_cat = st.selectbox("Variable Categórica (Eje X - Grupos):", cat_cols, index=default_cat)
        
    with col2:
        # Intentar sugerir MonthlyCharges u otros datos relevantes
        default_num = 0
        for target in ["MonthlyCharges", "tenure", "TotalCharges"]:
            if target in num_cols:
                default_num = num_cols.index(target)
                break
                
        var_num = st.selectbox("Variable Numérica (Eje Y - Distribución):", num_cols, index=default_num)

    st.markdown("---")
    
    col_chart, col_stats = st.columns([2, 1])
    
    with col_chart:
        st.markdown("#### Boxplot (Gráfico de Cajas)")
        
        fig, ax = plt.subplots(figsize=(8, 6))
        
        # Crear boxplot
        sns.boxplot(
            data=df, 
            x=var_cat, 
            y=var_num, 
            palette="Set2", 
            ax=ax,
            showmeans=True, 
            meanprops={"marker":"o", "markerfacecolor":"white", "markeredgecolor":"black", "markersize":"8"}
        )
        
        ax.set_title(f"Distribución de {var_num} según {var_cat}", fontsize=14, pad=15)
        ax.set_xlabel(var_cat, fontsize=12)
        ax.set_ylabel(var_num, fontsize=12)
        
        sns.despine()
        st.pyplot(fig)
        
    with col_stats:
        st.markdown("#### Promedios por Grupo")
        st.write("Media aritmética calculada para cada grupo (representada por el punto blanco en el gráfico):")
        
        # Calcular promedios por categoría
        promedios = df.groupby(var_cat)[var_num].mean().round(2).reset_index()
        promedios.columns = [var_cat, f"Promedio ({var_num})"]
        
        st.dataframe(promedios, use_container_width=True)
        
        st.info(
            "💡 **Sugerencias de Análisis:**\n\n"
            "- **`MonthlyCharges` vs `Churn`:** Suele verse que los clientes con mayor cargo mensual tienen más probabilidad de fuga.\n"
            "- **`tenure` vs `Churn`:** Los clientes con menor antigüedad (tenure) suelen ser los que más abandonan el servicio.\n"
            "- **`TotalCharges` vs `Contract`:** Observa cómo los contratos a largo plazo acumulan mayores cargos totales."
        )

    st.divider()
    
    if st.button("Continuar a Bivariado (cat vs cat)"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 8)
        st.session_state['paso_actual'] = "8. Bivariado (cat vs cat)"
        st.rerun()
