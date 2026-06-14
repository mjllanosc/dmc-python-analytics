import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show():
    st.header("Paso 10: Hallazgos Clave y Conclusiones")
    
    if 'df' not in st.session_state:
        st.warning("Por favor, carga el dataset en el Paso 0.")
        return
        
    df = st.session_state['df']
    
    st.markdown("### 1. Visualización Resumen: Tasa General de Fuga (Churn)")
    
    if "Churn" in df.columns:
        col_chart, col_metrics = st.columns([1, 1])
        
        with col_chart:
            fig, ax = plt.subplots(figsize=(6, 6))
            conteo_churn = df["Churn"].value_counts()
            
            # Gráfico circular (Pie chart)
            ax.pie(
                conteo_churn, 
                labels=conteo_churn.index, 
                autopct='%1.1f%%', 
                startangle=90, 
                colors=["#2ecc71", "#e74c3c"],
                wedgeprops={'edgecolor': 'white', 'linewidth': 2}
            )
            ax.set_title("Proporción Global de Churn", fontsize=14, pad=10)
            st.pyplot(fig)
            
        with col_metrics:
            st.write("")
            st.write("")
            st.write("")
            st.metric(label="Total de Clientes", value=f"{len(df):,}")
            churn_rate = (conteo_churn.get("Yes", 0) / len(df)) * 100
            st.metric(label="Tasa de Fuga Global", value=f"{churn_rate:.1f}%")
            st.info("Esta es la métrica base. Cualquier segmento que supere este porcentaje representa un grupo de alto riesgo.")
    else:
        st.info("El dataset actual no contiene la variable 'Churn' para mostrar el resumen visual.")
        
    st.divider()
    
    st.markdown("### 2. Principales Insights y Toma de Decisiones")
    st.write(
        "A partir del Análisis Exploratorio de Datos (EDA) realizado, hemos identificado los principales "
        "factores de riesgo. A continuación, se presentan 5 conclusiones orientadas a la acción comercial:"
    )
    
    # 5 conclusiones orientadas a negocio
    st.markdown("""
    1. **Los Contratos Mensuales son el Mayor Riesgo:**
       - **Hallazgo:** La inmensa mayoría de las fugas provienen de clientes con contratos de mes a mes (Month-to-month).
       - **Acción:** Diseñar campañas de fidelización que ofrezcan descuentos o beneficios exclusivos por migrar a contratos de 1 o 2 años.
       
    2. **Problemas de Retención Temprana (Antigüedad):**
       - **Hallazgo:** Los clientes con menor antigüedad (*tenure*) tienen una probabilidad drásticamente mayor de abandonar el servicio durante los primeros meses.
       - **Acción:** Implementar un programa de *Onboarding* robusto durante los primeros 3 a 6 meses, con soporte prioritario y llamadas de seguimiento para asegurar la satisfacción inicial.
       
    3. **Insatisfacción Potencial en Fibra Óptica:**
       - **Hallazgo:** Los usuarios con servicio de Fibra Óptica presentan tasas de fuga significativamente mayores que aquellos con DSL, a pesar de ser un servicio premium.
       - **Acción:** Investigar inmediatamente la calidad técnica del servicio de Fibra (cortes, velocidad real) y evaluar si el precio es percibido como demasiado alto frente al valor recibido.
       
    4. **Sensibilidad al Precio (Cargos Mensuales):**
       - **Hallazgo:** A mayor cargo mensual (*MonthlyCharges*), aumenta la proporción de clientes que cancelan.
       - **Acción:** Crear paquetes personalizados o planes de retención donde se ajusten los precios u ofrezcan servicios añadidos gratuitos a aquellos clientes de alto valor que muestren intención de baja.
       
    5. **Impacto del Método de Pago:**
       - **Hallazgo:** Los clientes que pagan mediante cheque electrónico (*Electronic check*) muestran una mayor tendencia a abandonar en comparación con aquellos que usan pagos automáticos (tarjetas de crédito o transferencias bancarias).
       - **Acción:** Fomentar la afiliación a métodos de pago automático mediante incentivos (por ejemplo, un descuento fijo de $5 en la factura mensual).
    """)
    
    st.divider()
    
    st.success("🏁 **¡Has completado el Análisis Exploratorio de Datos (EDA)!**")
    
    if st.button("Reiniciar Análisis y Volver al Inicio"):
        st.session_state['paso_maximo'] = 0
        st.session_state['paso_actual'] = "Home"
        if 'df' in st.session_state:
            del st.session_state['df']
        st.rerun()
