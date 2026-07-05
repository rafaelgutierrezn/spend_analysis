# Spend Analysis - Dashboard & Analysis Framework

Framework para análisis de gastos y spend optimization con dashboards interactivos. Soporta múltiples casos de uso en la misma estructura.

## 📁 Estructura del Proyecto

```
spend-analysis/
├── README.md                           # Este archivo
├── requirements.txt                    # Dependencias Python
├── .gitignore                          # Archivos a ignorar en git
│
├── dashboards/                         # Dashboards Streamlit
│   ├── plastictech/
│   │   └── app.py                     # Dashboard interactivo PlasticsTech
│   └── government/
│       └── app.py                     # Dashboard análisis contratos gobierno
│
├── data/                               # Datos (no se versionan en git)
│   ├── plastictech/
│   │   └── plastictech_transactions.csv
│   └── government/
│       ├── All_Contracts_PrimeTransactions_*.csv
│       └── ...
│
├── notebooks/                          # Análisis exploratorio & research
│   ├── plastictech/
│   │   ├── 01_exploration.ipynb       # Exploración inicial de datos
│   │   ├── 02_analysis.ipynb          # Análisis detallado
│   │   └── verify_numbers.ipynb       # Validación de números
│   └── government/
│       ├── 01_exploration.ipynb
│       ├── 02_analysis.ipynb
│       ├── category_analysis.ipynb
│       └── check_columns.ipynb
│
└── scripts/                            # Scripts de análisis reutilizables
    ├── plastictech/
    │   └── analysis.py                # Funciones de análisis PlasticsTech
    └── government/
        └── analysis.py                # Funciones de análisis Gobierno
```

## 🚀 Inicio Rápido

### 1. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2. Ejecutar dashboard PlasticsTech

```bash
streamlit run dashboards/plastictech/app.py
```

El dashboard se abrirá en: http://localhost:8501

### 3. Ejecutar dashboard Gobierno (cuando esté listo)

```bash
streamlit run dashboards/government/app.py
```

## 📊 Casos de Uso

### PlasticsTech - Spend Analysis
**Objetivo:** Identificar oportunidades de ahorro en gastos de manufactura.

**Análisis:**
- 💸 Variación de precios (min/max por producto)
- 🔗 Fragmentación de proveedores (consolidación)
- ⚠️ Riesgo de dependencia (single-source)

**Datos:** 543 transacciones, $2.1M gasto anual, 55 proveedores

**Oportunidad:** $550,822 en ahorros (26.2%)

**Ubicación:**
- Dashboard: `dashboards/plastictech/app.py`
- Data: `data/plastictech/`
- Notebooks: `notebooks/plastictech/`

---

### Government Contracts - Spend Intelligence
**Objetivo:** Análisis de contratos federales y gastos del gobierno.

**Análisis:**
- Aliases de proveedores (múltiples nombres, mismo UEI)
- Variación de precios en mismo contrato
- Análisis de contratos single-source vs competitivos

**Datos:** 1.3M transacciones, análisis de mercado federal

**Ubicación:**
- Dashboard: `dashboards/government/app.py` (en desarrollo)
- Data: `data/government/`
- Notebooks: `notebooks/government/`

## 🔄 Flujo de Trabajo

### Para exploración de datos
1. Ve a `notebooks/{caso}/01_exploration.ipynb`
2. Carga y explora los datos
3. Toma notas de hallazgos

### Para análisis detallado
1. Abre `notebooks/{caso}/02_analysis.ipynb`
2. Ejecuta análisis complejos
3. Verifica números en archivo de validación

### Para crear/actualizar dashboard
1. Modifica `dashboards/{caso}/app.py`
2. Ejecuta en local: `streamlit run dashboards/{caso}/app.py`
3. Prueba todas las páginas/interacciones
4. Commit cuando esté listo

## 📋 Checklist para nuevo caso de uso

Si agregas un nuevo caso de estudio (ej: "retail_analysis"):

```bash
# 1. Crear carpetas
mkdir -p dashboards/retail data/retail notebooks/retail scripts/retail

# 2. Crear archivos base
touch dashboards/retail/app.py          # Streamlit app
touch notebooks/retail/01_exploration.ipynb
touch notebooks/retail/02_analysis.ipynb
touch scripts/retail/analysis.py

# 3. Agregar datos a data/retail/
# 4. Actualizar README.md con nueva sección
```

## 🛠️ Herramientas & Librerías

- **Streamlit** - Dashboards interactivos
- **Pandas** - Manipulación de datos
- **Plotly** - Visualizaciones
- **NumPy** - Cálculos numéricos
- **Jupyter** - Notebooks para análisis

## 📌 Convenciones

- **Nombres de archivos:** `snake_case`
- **Nombres de carpetas:** `lowercase`
- **Nombres de variables:** `snake_case`
- **Nombres de funciones:** `snake_case`
- **Commitmessages:** Breve, en inglés, describe el cambio

## 🔒 .gitignore

Los siguientes archivos NO se versionan:

```
data/                  # Archivos CSV grandes
.streamlit/           # Caché de Streamlit
.venv/                # Ambiente virtual
__pycache__/          # Compilados Python
*.pyc                 # Bytecode
.DS_Store             # macOS
output/               # Reportes generados
```

## 📞 Soporte

Para preguntas sobre:
- **PlasticsTech:** Ver `notebooks/plastictech/02_analysis.ipynb`
- **Gobierno:** Ver `notebooks/government/02_analysis.ipynb`
- **Streamlit:** https://docs.streamlit.io

---

**Última actualización:** 2026-05-23  
**Mantenedor:** Supply4AI Team
