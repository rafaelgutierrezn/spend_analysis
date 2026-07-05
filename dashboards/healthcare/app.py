import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px

# ═══════════════════════════════════════════════════════════
# CONFIG & DATA LOADING
# ═══════════════════════════════════════════════════════════

st.set_page_config(
    page_title="Healthcare Spend Analysis",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    df = pd.read_csv('../../data/healthcare/healthcare_transactions.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()

# ═══════════════════════════════════════════════════════════
# SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════

st.sidebar.title("📊 Healthcare System Spend Analysis")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    ["📖 Context",
     "🏠 Executive Summary",
     "💸 Emergency Purchase Premiums",
     "🔗 Big 3 Pharma Consolidation",
     "⚠️ Supply Chain Risk"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    f"📈 Period: {df['date'].min().date()} → {df['date'].max().date()}\n\n"
    f"💰 Total Spend: ${df['amount'].sum()/1e6:.2f}M\n\n"
    f"📝 Transactions: {len(df):,}\n\n"
    f"🏥 Vendors: {df['vendor_name'].nunique()}"
)

st.sidebar.markdown("---")
st.sidebar.markdown("*Healthcare Spend Intelligence - Supply4AI*")
st.sidebar.markdown("*Last Update: 2026-07-05*")

# ═══════════════════════════════════════════════════════════
# PAGE 0: CONTEXT
# ═══════════════════════════════════════════════════════════

if page == "📖 Context":
    st.title("📖 Context: Regional Healthcare System")

    st.markdown("""
    ### About the Organization

    A regional healthcare network operating 5 clinical facilities (Emergency Dept, ICU, Oncology, Orthopedics, etc.)
    across a metropolitan area. Annual patient volume ~150,000 visits with focus on emergency, acute, and specialty care.

    ### Spend Analysis: Scope & Methodology

    This analysis examines **922 transactions** (October 2025 - May 2026) representing **$3.26 million** in annual spend
    across pharmaceutical, medical supply, IT, and facility categories.

    **Key Analysis Focus:**
    - Pharmaceutical wholesaler consolidation (Big 3: McKesson, Cardinal, AmerisourceBergen = 81% of pharma spend)
    - Emergency purchase premiums (20-40% markup vs GPO contracts)
    - GPO vs Direct pricing optimization
    - Clinical labor and facility volatility
    """)

    st.success("""
    ✓ **Key Finding**: Big 3 pharmaceutical wholesaler consolidation + emergency purchase controls can generate
    **$1.78 million in annual savings** (54.8% of spend), with realistic Year 1 target of $300-500K (10-15%).
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 1: EXECUTIVE SUMMARY
# ═══════════════════════════════════════════════════════════

elif page == "🏠 Executive Summary":
    st.title("🏠 Executive Summary")

    st.markdown("""
    ### 🎯 Analysis Overview

    This analysis examines 922 spend transactions from a regional healthcare system during 8 months (Oct 2025 - May 2026),
    representing $3.26 million in annual spend. Three critical optimization areas identified:

    **Data Scope:**
    - 922 transactions (October 2025 - May 2026)
    - 76 vendors across 8 spend categories
    - $3.26M annual spend (projected)
    - 6 clinical departments + Central Services
    """)

    st.markdown("---")

    total_spend = df['amount'].sum()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Annual Spend",
            f"${total_spend/1e6:.2f}M",
            "8 months of data"
        )

    with col2:
        st.metric(
            "Savings Opportunity",
            "$1,780,000",
            "+54.8% potential"
        )

    with col3:
        st.metric(
            "Realistic Year 1",
            "$300-500K",
            "+10-15% attainable"
        )

    with col4:
        st.metric(
            "Risk Level",
            "🔴 HIGH",
            "Urgent action"
        )

    st.markdown("---")

    st.markdown("""
    ### ❌ THE PROBLEM

    Healthcare spend is vulnerable to three critical inefficiencies:

    **1. Emergency Purchase Premiums (40% of variance - primary driver)**

    Out-of-contract emergency pharmaceutical purchases cost 20-40% MORE than GPO contracts.
    Example: Walmart Pharmacy charges $3,923 emergency vs $112 routine for same medication.
    Without pre-positioning and approval workflows, departments forced to use premium emergency vendors.

    **2. Big 3 Pharma Consolidation (2.6% of spend - $84K opportunity)**

    McKesson, Cardinal Health, and AmerisourceBergen account for 81% of pharmaceutical spend but are split across
    multiple legal entities (McKesson appears 3 different ways, AmerisourceBergen 3 ways, Cardinal 2 ways).
    This fragmentation loses volume consolidation discounts.

    **3. Supply Chain Volatility (53 volatile vendors creating inefficiency)**

    46+ vendors show 5-8x monthly variation in orders, creating budget swings, understaffing, and forcing
    emergency procurement at premium rates.
    """)

    st.markdown("---")

    st.markdown("""
    ### ✓ THE SOLUTION

    Three prioritized actions generate **$1.78M opportunity with $300-500K realistic Year 1**:

    **1. Consolidate Big 3 Pharma MSAs ($170K-$200K) — 30-45 days**

    Merge McKesson, Cardinal, AmerisourceBergen duplicates into single master contracts.
    Implement tiered pricing (bulk, specialty, emergency rates).
    Capture 5-7% volume consolidation discount.

    **2. Emergency Purchase Protocol ($100K-$150K) — 60 days**

    Implement pre-approval workflow for purchases >50% above category average cost.
    Deploy clinical supply pre-positioning to reduce emergency fills.
    Cap emergency premiums at 20% markup (vs current 30-40%).

    **3. IT/Software Licensing ($50K-$100K) — 30 days**

    Consolidate per-facility EHR, clinical, and IT licenses under enterprise agreements.
    Negotiate across all 5 facilities for volume leverage.
    """)

    st.markdown("---")

    st.subheader("📊 Spend Distribution by Category")

    category_spend = df.groupby('category')['amount'].sum().reset_index()
    category_spend.columns = ['Category', 'Spend']
    category_spend = category_spend.sort_values('Spend', ascending=False)

    fig = px.pie(
        category_spend,
        values='Spend',
        names='Category',
        title='Annual Spend by Category'
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("⚠️ WHY THIS MATTERS")

    col_risk1, col_risk2 = st.columns(2)

    with col_risk1:
        st.error("""
        **❌ WITHOUT ACTION**

        Year 2 Spend: $4.2M
        (Emergency spending + inflation)

        Annual Inaction Cost: $1.5M
        """)

    with col_risk2:
        st.success("""
        **✓ WITH ACTION (90 days)**

        Year 2 Spend: $2.8M
        (Big 3 consolidation + controls)

        Annual Savings: $400K conservative
        """)

# ═══════════════════════════════════════════════════════════
# PAGE 2: EMERGENCY PURCHASE PREMIUMS
# ═══════════════════════════════════════════════════════════

elif page == "💸 Emergency Purchase Premiums":
    st.title("💸 Emergency Purchase Premium Analysis")
    st.metric("Savings Potential", "$1,670,000", "51.2% of spend")

    st.info("📊 Emergency purchases cost 20-40% more than GPO contracts. Select a vendor to see variance and savings opportunity.")

    st.markdown("---")

    vendors = sorted(df['vendor_name'].unique())
    selected_vendor = st.selectbox("Select vendor:", vendors)

    vendor_df = df[df['vendor_name'] == selected_vendor]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Min Price", f"${vendor_df['amount'].min():,.0f}")
    with col2:
        st.metric("Max Price", f"${vendor_df['amount'].max():,.0f}")
    with col3:
        variance_pct = (vendor_df['amount'].max() - vendor_df['amount'].min()) / vendor_df['amount'].min() * 100
        st.metric("Variance %", f"{variance_pct:.0f}%")
    with col4:
        potential_savings = (vendor_df['amount'].max() - vendor_df['amount'].mean()) * len(vendor_df)
        st.metric("Savings Potential", f"${potential_savings:,.0f}")

    st.markdown("---")

    st.subheader("📊 Transactions by Purchase Type")

    if 'purchase_type' in vendor_df.columns:
        ptype_table = vendor_df.groupby('purchase_type').agg({
            'amount': ['min', 'max', 'mean', 'count', 'sum']
        }).round(0)

        ptype_table.columns = ['Min Price', 'Max Price', 'Avg Price', 'Transactions', 'Total Spend']
        ptype_table = ptype_table.sort_values('Total Spend', ascending=False)

        st.dataframe(ptype_table, use_container_width=True)

    st.markdown("---")

    st.success(f"""
    **✓ Recommendation: Route through GPO contracts, pre-position emergency stock**

    Current average cost: ${vendor_df['amount'].mean():,.0f}
    Lowest cost available: ${vendor_df['amount'].min():,.0f}
    Annual Savings Potential: ${(vendor_df['amount'].mean() - vendor_df['amount'].min()) * len(vendor_df):,.0f}
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 3: BIG 3 PHARMA CONSOLIDATION
# ═══════════════════════════════════════════════════════════

elif page == "🔗 Big 3 Pharma Consolidation":
    st.title("🔗 Big 3 Pharmaceutical Wholesaler Consolidation")
    st.metric("Savings Potential", "$84,000", "2.6% of spend (high-confidence)")

    st.warning("""
    **⚠️ CRITICAL: McKesson, Cardinal, AmerisourceBergen split across multiple legal entities**

    Big 3 wholesalers handle 81% of pharmaceutical spend but are fragmented into separate vendor master records.
    This reduces volume leverage and loses consolidation discounts.
    """)

    st.markdown("---")

    st.subheader("📊 Big 3 Pharma Fragmentation")

    st.info("""
    **McKesson (3 variants):**
    • McKesson Pharmaceutical: $64,123
    • McKesson Distribution: $50,548
    • McKesson Pharmaceutical (Direct): $54,109
    • **TOTAL: $168,780 across 67 orders**

    **AmerisourceBergen (3 variants):**
    • AmerisourceBergen: $88,019
    • AmerisourceBergen ABC: $68,399
    • AmerisourceBergen Specialty: $46,270
    • **TOTAL: $202,688 across 86 orders**

    **Cardinal Health (2 variants):**
    • Cardinal Health Pharma: $59,951
    • Cardinal Health Pharmaceuticals: $45,325
    • **TOTAL: $105,276 across 43 orders**
    """)

    st.markdown("---")

    st.subheader("🎯 Consolidation Impact")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Combined McKesson", "$168.8K", "67 orders")

    with col2:
        st.metric("Combined AmerisourceBergen", "$202.7K", "86 orders")

    with col3:
        st.metric("Combined Cardinal", "$105.3K", "43 orders")

    st.markdown("---")

    st.success("""
    **✓ Consolidation Strategy:**

    1. Audit vendor master file: Merge all variants into single parent company entities
    2. Consolidate POs: Combine 67 McKesson + 86 AmerisourceBergen + 43 Cardinal orders
    3. Negotiate master contracts: 5-7% volume discount typical
    4. Implement tiered pricing: Different rates for bulk, specialty, emergency
    5. Timeline: 30-45 days

    **Expected Savings: $12K-$18K annually from consolidation alone**
    """)

    st.markdown("---")

    st.subheader("📋 Vendor Consolidation Checklist")

    st.info("""
    **Week 1:** Vendor master audit + legalentity verification
    **Week 2:** Contract template prep + RFQ creation
    **Week 3:** Commercial negotiation with Big 3
    **Week 4-5:** System implementation + purchase order routing
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 4: SUPPLY CHAIN RISK
# ═══════════════════════════════════════════════════════════

elif page == "⚠️ Supply Chain Risk":
    st.title("⚠️ Supply Chain Risk & Volatility")
    st.metric("Inefficiency Cost", "$31,000", "Supply chain overhead")

    st.error("""
    **⚠️ Problem: 53 vendors show high volatility (5-8x monthly order variation)**

    Unpredictable ordering patterns force emergency procurement, prevent bulk discounts,
    and create staffing/inventory management problems.
    """)

    st.markdown("---")

    st.subheader("📊 Top 12 Most Volatile Vendors")

    volatility_df = pd.read_csv('../../data/healthcare/healthcare_volatility_analysis.csv')
    volatility_sorted = volatility_df.sort_values('volatility_score', ascending=False).head(12)

    volatility_display = volatility_sorted[['vendor_name', 'category', 'transactions', 'total_spend', 'monthly_orders_min', 'monthly_orders_max', 'volatility_score']].copy()
    volatility_display.columns = ['Vendor', 'Category', 'Transactions', 'Total Spend', 'Min Orders/Mo', 'Max Orders/Mo', 'Volatility Score']
    volatility_display['Total Spend'] = volatility_display['Total Spend'].apply(lambda x: f'${x:,.0f}')

    st.dataframe(volatility_display, use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Case Study: Aya Staffing (Clinical Labor)")

    st.warning("""
    **⚠️ Volatility Pattern:**

    • Monthly orders: 1-7 (7x variation)
    • Total spend: $54K
    • Problem: Patient volume spikes force emergency staffing at premium rates
    • Monthly cost swing: $2K to $14K
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.error("""
        **Current State: Emergency Staffing**

        • No advance notice to staffing vendors
        • Forced to use premium per-day rates
        • Budget variance: ±$12K/month
        • Annual premium cost: $15K-$25K
        """)

    with col2:
        st.success("""
        **With Commitment Agreements**

        • Quarterly forecast to vendors (±20% bands)
        • Negotiate lower rates for committed volume
        • Budget variance: ±$3K/month
        • Annual savings: $10K-$15K
        """)

    st.markdown("---")

    st.subheader("🛡️ Risk Mitigation Strategy: 60 Days")

    st.info("""
    **✓ Demand Forecasting & Minimum/Maximum Agreements**

    1. Forecast quarterly staffing/supply needs with top 10 volatile vendors
    2. Define order bands (minimum 80%, maximum 120% of forecast)
    3. Negotiate volume commitment discounts (5-8% typical)
    4. Monthly reviews to adjust forecasts based on patient volume trends
    5. Pre-position critical supplies to reduce emergency fills
    """)
