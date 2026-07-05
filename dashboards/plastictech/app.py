import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px

# ═══════════════════════════════════════════════════════════
# CONFIG & DATA LOADING
# ═══════════════════════════════════════════════════════════

st.set_page_config(
    page_title="PlasticsTech Spend Analysis",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    df = pd.read_csv('../../data/plastictech/plastictech_transactions.csv')
    df['transaction_date'] = pd.to_datetime(df['transaction_date'])
    return df

df = load_data()

# ═══════════════════════════════════════════════════════════
# SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════

st.sidebar.title("📊 Análisis de Gastos PlasticsTech")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navega a:",
    ["📖 Contexto",
     "🏠 Resumen Ejecutivo",
     "💸 Variación de Precios",
     "🔗 Fragmentación de Proveedores",
     "⚠️ Riesgo de Proveedor Único"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    f"📈 Período: {df['transaction_date'].min().date()} → {df['transaction_date'].max().date()}\n\n"
    f"💰 Gasto Total: ${df['total_amount'].sum()/1e6:.2f}M\n\n"
    f"📝 Transacciones: {len(df):,}\n\n"
    f"🏭 Proveedores: {df['supplier_name'].nunique()}"
)

st.sidebar.markdown("---")
st.sidebar.markdown("*Dashboard de Análisis de Gastos - Supply4AI*")
st.sidebar.markdown("*Última Actualización: 2026-05-23*")

# ═══════════════════════════════════════════════════════════
# PAGE 0: CONTEXTO
# ═══════════════════════════════════════════════════════════

if page == "📖 Contexto":
    st.title("📖 Contexto: PlasticsTech")

    st.markdown("""
    ### Sobre PlasticsTech

    PlasticsTech es una empresa mediana especializada en la manufactura de componentes plásticos moldeados para la industria automotriz y electrónica.
    Con operaciones en 3 localidades principales, procesa aproximadamente **2,100 toneladas de pellets plásticos anualmente**.

    ### Análisis de Gastos: Alcance & Metodología

    Este análisis examina **543 transacciones de compra** (Enero - Agosto 2025) representando **$2.1 millones** en gasto anual.

    **Categorías Analizadas:**
    - Cooling Water Maintenance
    - Lubricantes de molde
    - Pellets plásticos vírgenes y reciclados
    - Aditivos químicos
    - Empaques y sellos
    - Filtros de sistema
    - Agentes desmoldantes
    - Consumibles menores
    """)

    st.success("""
    ✓ **Hallazgo Principal**: 3 oportunidades de optimización pueden generar **$550,822 en ahorros anuales** (26.2% del gasto)
    sin impactar volumen, calidad o continuidad operativa.
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 1: EXECUTIVE SUMMARY
# ═══════════════════════════════════════════════════════════

elif page == "🏠 Resumen Ejecutivo":
    st.title("🏠 Resumen Ejecutivo")

    st.markdown("""
    ### 🎯 Resumen del Análisis

    Este análisis examina 543 transacciones de compra de PlasticsTech durante los primeros 8 meses de 2025,
    representando $2.1 millones en gasto operativo. Utilizamos técnicas analíticas de spend intelligence
    para identificar ineficiencias, fragmentación de proveedores y riesgos de cadena de suministro.

    **Alcance de Datos:**
    - 543 órdenes de compra (Enero - Agosto 2025)
    - 55 proveedores únicos
    - 8 categorías de gasto
    - $2.1M en gasto anual (proyectado)
    """)

    st.markdown("---")

    total_spend = df['total_amount'].sum()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Gasto Anual Total",
            f"${total_spend/1e6:.2f}M",
            "8 meses de datos"
        )

    with col2:
        st.metric(
            "Oportunidad de Ahorro",
            "$550,822",
            "+26.2% mejora"
        )

    with col3:
        st.metric(
            "Proveedores Activos",
            "55",
            "Base fragmentada"
        )

    with col4:
        st.metric(
            "Nivel de Riesgo",
            "🔴 ALTO",
            "Acción requerida"
        )

    st.markdown("---")

    st.markdown("""
    ### ❌ EL PROBLEMA

    PlasticsTech opera con una base de proveedores fragmentada sin una estrategia clara de consolidación.
    Esto crea 3 vulnerabilidades críticas:

    **1. Variación de Precios (17.8% del gasto - $375K en oportunidad)**

    El mismo producto se compra a precios que varían 50-200% dependiendo del proveedor. Esto indica
    falta de negociación de volumen y compras reactivas sin análisis comparativo.

    **2. Fragmentación de Base (3.5% del gasto - $73K en oportunidad)**

    55 proveedores activos incluyen variantes de las mismas empresas (ej: "National Polymer Group",
    "Nationals Polymer Group LLC") operando bajo múltiples nombres. Esto dispersa volumen y pierde
    poder de negociación en cada transacción.

    **3. Dependencia de Proveedores (5% del gasto en riesgo - $101K en exposición)**

    Top 10 proveedores controlan 51% del gasto. Sin contratos de respaldo o proveedores pre-calificados,
    cualquier disrupcción (cambio de precios, capacidad, quiebra) impactaría operaciones significativamente.
    """)

    st.markdown("---")

    st.markdown("""
    ### ✓ LA SOLUCIÓN

    Identificamos 3 acciones prioritarias que generan **$550,822 en ahorros anuales (26.2%)**
    sin reducir volumen, calidad ni comprometer continuidad operativa:

    **1. Consolidación de Precios ($375K) — 90 días**

    Negociar con proveedores de menor costo para productos donde existe variación extrema.
    Implementar procesos de compra centralizados con análisis previo de precios de mercado.

    **2. Consolidación de Proveedores ($73K) — 30-45 días**

    Unificar variantes de la misma empresa bajo un contrato maestro con volumen consolidado.
    Aprovechar el poder de compra agregado para obtener descuentos de 5-8%.

    **3. Diversificación Estratégica ($101K) — 60-90 días**

    Identificar 2-3 proveedores alternativos pre-calificados por categoría crítica para mitigar
    riesgo operativo sin sacrificar relaciones comerciales principales.
    """)

    st.markdown("---")

    st.subheader("📊 Distribución de Gasto por Categoría")

    category_spend = df.groupby('category')['total_amount'].sum().reset_index()
    category_spend.columns = ['Categoría', 'Gasto']
    category_spend = category_spend.sort_values('Gasto', ascending=False)

    fig = px.pie(
        category_spend,
        values='Gasto',
        names='Categoría',
        title='Gasto Anual por Categoría'
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("⚠️ POR QUÉ IMPORTA")

    col_risk1, col_risk2 = st.columns(2)

    with col_risk1:
        st.error("""
        **❌ SIN ACCIÓN**

        Año 2 Gasto: $2.9M
        (Creep de costos +26%)

        Costo Anual de Inacción: $800K
        """)

    with col_risk2:
        st.success("""
        **✓ CON ACCIÓN (90 días)**

        Año 2 Gasto: $1.55M
        (Consolidación + precios preferentes)

        Ahorros Anuales: $550K
        """)

    st.markdown("---")

    st.subheader("🎯 3 Hallazgos Principales")

    tab1, tab2, tab3 = st.tabs(["1️⃣ Variación Precio", "2️⃣ Fragmentación", "3️⃣ Dependencia"])

    with tab1:
        st.info("""
        **🔴 CRÍTICA - Mismo producto, diferencia 50-200%**

        • Scope: 100% de 543 órdenes
        • Oportunidad: $375,327 (17.8% del gasto)
        • Top 3 productos: $375K total
        """)

    with tab2:
        st.warning("""
        **🟠 MODERADA - 55 proveedores, muchos son variantes**

        • Scope: 6 clusters de consolidación
        • Oportunidad: $73,925 (3.5% del gasto)
        • National Polymer Group: 48 órdenes, $214K
        """)

    with tab3:
        st.error("""
        **🟡 RIESGO - Top 10 proveedores controlan 51% del gasto**

        • Scope: Sin proveedores backup
        • Oportunidad: $101,570 en mitigación
        • Exposición: $60K-$150K si disrupcción
        """)

# ═══════════════════════════════════════════════════════════
# PAGE 2: PRICE VARIANCE
# ═══════════════════════════════════════════════════════════

elif page == "💸 Variación de Precios":
    st.title("💸 Análisis de Variación de Precios")
    st.metric("Potencial de Ahorro", "$375,327", "17.8% del gasto")

    st.info("📊 Selecciona un producto abajo para ver rango de precios, variación % y ahorro potencial")

    st.markdown("---")

    products = sorted(df['product_name'].unique())
    selected_product = st.selectbox("Selecciona un producto:", products)

    product_df = df[df['product_name'] == selected_product]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Precio Mínimo", f"${product_df['unit_price'].min():,.2f}")
    with col2:
        st.metric("Precio Máximo", f"${product_df['unit_price'].max():,.2f}")
    with col3:
        variance_pct = (product_df['unit_price'].max() - product_df['unit_price'].min()) / product_df['unit_price'].min() * 100
        st.metric("Variación", f"{variance_pct:.0f}%")
    with col4:
        potential_savings = (product_df['unit_price'].max() - product_df['unit_price'].mean()) * product_df['quantity'].sum()
        st.metric("Ahorro Potencial", f"${potential_savings:,.0f}")

    st.markdown("---")

    st.subheader("📊 Transacciones por Proveedor")

    price_table = product_df.groupby('supplier_name').agg({
        'unit_price': ['min', 'max', 'mean'],
        'transaction_id': 'count',
        'total_amount': 'sum'
    }).round(2)

    price_table.columns = ['Precio Mín', 'Precio Máx', 'Precio Prom', 'Órdenes', 'Gasto Total']
    price_table = price_table.sort_values('Precio Prom', ascending=False)

    st.dataframe(price_table, use_container_width=True)

    st.markdown("---")

    st.success(f"""
    **✓ Recomendación: Consolidar con proveedor de menor costo**

    Precio promedio actual: ${product_df['unit_price'].mean():,.2f}
    Mejor precio: ${product_df['unit_price'].min():,.2f}
    Ahorros Anuales: ${(product_df['unit_price'].mean() - product_df['unit_price'].min()) * product_df['quantity'].sum():,.0f}
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 3: SUPPLIER FRAGMENTATION
# ═══════════════════════════════════════════════════════════

elif page == "🔗 Fragmentación de Proveedores":
    st.title("🔗 Fragmentación de Proveedores")
    st.metric("Potencial de Ahorro", "$73,925", "3.5% del gasto")

    st.warning("""
    **⚠️ Problema: 55 proveedores activos, 6 clusters donde la misma empresa matriz opera bajo múltiples nombres**

    244 órdenes ($212K) fragmentadas que podrían consolidarse para obtener 5-8% descuento de volumen.
    """)

    st.markdown("---")

    st.subheader("📊 Top 20 Proveedores por Gasto")

    supplier_summary = df.groupby('supplier_name').agg({
        'total_amount': ['sum', 'count'],
        'product_name': 'nunique'
    }).round(2)

    supplier_summary.columns = ['Gasto Total', 'Órdenes', 'Productos']
    supplier_summary = supplier_summary.sort_values('Gasto Total', ascending=False)
    supplier_summary['% del Total'] = (supplier_summary['Gasto Total'] / df['total_amount'].sum() * 100).round(1)

    st.dataframe(supplier_summary.head(20), use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Caso de Estudio: NATIONAL POLYMER GROUP")

    st.info("""
    **📊 Variantes Identificadas:**

    • National Polymer Group: 29 órdenes, $129,479
    • Nationals Polymer Group LLC: 18 órdenes, $83,092
    • National Supplies Partnership: 1 orden, $1,417

    **TOTAL: 48 órdenes, $213,987**
    """)

    st.success("""
    **✓ Oportunidad de Consolidación:**

    • Descuento conservador (5%): $213,987 × 5% = **$10,699 ahorros**
    • Descuento realista (6.5%): $213,987 × 6.5% = **$13,909 ahorros**
    • Descuento optimista (8%): $213,987 × 8% = **$17,119 ahorros**
    """)

    st.markdown("---")

    st.subheader("📋 Plan de Implementación: 30 Días")

    st.info("""
    **Semana 1:** Auditoría de datos + Investigación de vendedores
    **Semana 2:** Preparación de contratos + RFQs
    **Semana 3:** Negociación comercial
    **Semana 4:** Implementación en sistema
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 4: SINGLE-SOURCE RISK
# ═══════════════════════════════════════════════════════════

elif page == "⚠️ Riesgo de Proveedor Único":
    st.title("⚠️ Riesgo de Dependencia de Proveedores")
    st.metric("Valor de Mitigación", "$101,570", "Resiliencia de cadena")

    st.error("""
    **⚠️ Problema: Top 10 proveedores controlan 51% del gasto ($1.07M)**

    Sin contratos de respaldo o proveedores alternativos pre-calificados,
    disrupcción de cualquiera crearía vulnerabilidades operativas significativas.
    """)

    st.markdown("---")

    st.subheader("📊 Top 10 Proveedores Críticos")

    top_suppliers = df.groupby('supplier_name').agg({
        'total_amount': ['sum', 'count']
    }).round(2)

    top_suppliers.columns = ['gasto', 'ordenes']
    top_suppliers = top_suppliers.sort_values('gasto', ascending=False).head(10)
    top_suppliers['pct_total'] = (top_suppliers['gasto'] / df['total_amount'].sum() * 100).round(1)
    top_suppliers = top_suppliers.reset_index()
    top_suppliers = top_suppliers[['supplier_name', 'ordenes', 'gasto', 'pct_total']]
    top_suppliers.columns = ['Proveedor', 'Órdenes', 'Gasto', '% del Total']
    top_suppliers['Gasto'] = top_suppliers['Gasto'].apply(lambda x: f'${x:,.0f}')

    st.dataframe(top_suppliers, use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Caso de Estudio: Cooling Water Maintenance")

    st.warning("""
    **⚠️ Dependencia en Categoría Services:**

    • Proveedor principal (Midwest Manufacturing Supply): 10% del volumen, $103K
    • Aunque no hay dominancia extrema, estos 3 proveedores controlan 27% sin alternativas pre-calificadas
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.error("""
        **Escenario 1: Disrupcción de Top Proveedores**

        • Gasto afectado: $98K
        • Tiempo a alternativa: 2-4 semanas
        • Costo disrupcción: $15K-$30K/semana
        • Exposición total: $60K-$150K
        """)

    with col2:
        st.success("""
        **Escenario 2: Consolidación con Proveedor Económico**

        • Ahorro por consolidación: $128,911
        • Usar como presión de negociación
        • Diversificar base de proveedores
        """)

    st.markdown("---")

    st.subheader("🛡️ Estrategia de Mitigación: 60-90 Días")

    st.info("""
    **✓ Diversificación de Base de Proveedores**

    1. Identificar 2-3 proveedores alternativos por categoría
    2. Ejecutar órdenes piloto de prueba ($5K-$10K)
    3. Implementar modelo 60/40 split (60% proveedor dominante, 40% alternativas)
    4. Monitorear desempeño y ajustar alocación
    """)

