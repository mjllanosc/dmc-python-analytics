# DMC Python Analytics

## 🎯 Descripción del proyecto
Este caso de estudio es desarrollado como un proyecto aplicado, cuyo entregable principal es una aplicación interactiva construida en Python utilizando Streamlit, orientada al Análisis Exploratorio de Datos (EDA) del dataset **TelcoCustomerChurn.csv**.

El objetivo principal de este proyecto no es construir modelos predictivos, sino analizar, limpiar, transformar y visualizar los datos para identificar patrones asociados a la fuga de clientes (Churn), aplicando de manera integrada los conceptos y conocimientos adquiridos a lo largo de la especialización de Python Analytics.

## 🚀 Instrucciones de ejecución

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/mjllanosc/dmc-python-analytics.git
   cd dmc-python-analytics
   ```

2. **Crear y activar un entorno virtual (opcional pero recomendado):**
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En macOS/Linux:
   source venv/bin/activate
   ```

3. **Instalar las dependencias:**
   Ejecuta el siguiente comando para instalar las librerías necesarias:
   ```bash
   pip install -r requirements.txt
   ```
   *(Nota: Asegúrate de tener las librerías mencionadas en `app.py` instaladas como `streamlit`, `pandas`, `numpy`, `matplotlib`, `seaborn`, `plotly`).*

4. **Ejecutar la aplicación Streamlit:**
   ```bash
   streamlit run app.py
   ```

## 🔗 Links relevantes
- **Aplicación Desplegada:** [Streamlit Cloud - dmc-python-analytics](https://dmc-python-analytics-mjllanosc.streamlit.app/)
- **Repositorio en GitHub:** [dmc-python-analytics](https://github.com/mjllanosc/dmc-python-analytics)
- **Autor:** Merwin Johel Llanos Cueva (Módulo: Python Analytics, 2026)

## 📸 Capturas de la app

**Home**
<img src="capturas/home.png" width="800">

**Carga del dataset**
<img src="capturas/step01.png" width="800">

**Análisis de valores faltantes**
<img src="capturas/step04.png" width="800">

**Análisis bivariado (numérico vs categórico)**
<img src="capturas/step07.png" width="800">

**Análisis bivariado (categórico vs categórico)**
<img src="capturas/step08.png" width="800">

**Hallazgos clave**
<img src="capturas/step10.png" width="800">
