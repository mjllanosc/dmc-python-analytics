import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 9: Análisis Dinámico por Parámetros")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    # Obtener columnas
    if 'cat_cols' in st.session_state:
        cat_cols = st.session_state['cat_cols']
    else:
        cat_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()
        cat_cols = sorted(cat_cols, key=str.lower)
        
    st.write(
        "En este paso puedes aplicar filtros combinados para analizar un segmento específico de clientes. "
        "Selecciona primero qué variables quieres usar como filtro."
    )
    
    st.markdown("### 1. Configuración de Filtros")
    
    # Multiselect para elegir qué columnas usar como filtro
    filtros_activos = st.multiselect(
        "¿Por qué variables deseas filtrar los datos?", 
        options=cat_cols,
        default=["Contract"] if "Contract" in cat_cols else []
    )
    
    df_filtrado = df.copy()
    
    if len(filtros_activos) > 0:
        st.write("**Selecciona los valores permitidos para cada variable:**")
        cols = st.columns(len(filtros_activos))
        
        # Generar controles dinámicos según las columnas elegidas
        for i, col in enumerate(filtros_activos):
            with cols[i]:
                valores_unicos = df[col].dropna().unique().tolist()
                seleccion = st.multiselect(f"Filtro para {col}:", options=valores_unicos, default=valores_unicos)
                
                # Aplicar el filtro al dataframe
                df_filtrado = df_filtrado[df_filtrado[col].isin(seleccion)]
                
    st.markdown("### 2. Resultados del Segmento")
    
    st.success(f"El segmento actual contiene **{df_filtrado.shape[0]}** clientes ({round(df_filtrado.shape[0]/len(df)*100, 1)}% del total).")
    
    if df_filtrado.shape[0] == 0:
        st.error("No hay datos que coincidan con los filtros seleccionados.")
    else:
        # Pestañas para ver datos y gráficos
        tab1, tab2 = st.tabs(["Vista de Datos", "Análisis del Segmento (Churn)"])
        
        with tab1:
            st.dataframe(df_filtrado.head(100), use_container_width=True)
            st.caption("Mostrando hasta 100 registros del segmento filtrado.")
            
        with tab2:
            if "Churn" in df_filtrado.columns:
                col_chart, col_text = st.columns([2, 1])
                
                with col_chart:
                    fig, ax = plt.subplots(figsize=(6, 4))
                    sns.countplot(data=df_filtrado, x="Churn", palette="pastel", ax=ax)
                    ax.set_title(f"Distribución de Churn en este segmento", fontsize=12)
                    sns.despine()
                    st.pyplot(fig)
                    
                with col_text:
                    st.write("**Tasa de Abandono (Churn Rate)**")
                    tasa = (df_filtrado["Churn"] == "Yes").mean() * 100 if "Yes" in df_filtrado["Churn"].values else 0
                    if df_filtrado["Churn"].dtype == bool:
                        tasa = df_filtrado["Churn"].mean() * 100
                    st.metric(label="Churn Rate", value=f"{tasa:.1f}%")
                    st.info("Compara cómo esta tasa sube o baja cuando modificas los filtros de arriba.")
            else:
                st.info("La variable 'Churn' no se encuentra en el dataset para graficar la tasa de abandono.")

    st.divider()
    
    if st.button("Continuar a Hallazgos clave"):
        st.session_state['paso_maximo'] = max(st.session_state['paso_maximo'], 10)
        st.session_state['paso_actual'] = "10. Hallazgos clave"
        st.rerun()
