import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import plotly.express as px

# ═══════════════════════════════════════════════════════════
# CONFIG & DATA LOADING
# ═══════════════════════════════════════════════════════════

st.set_page_config(
    page_title="Professional Services Spend Analysis",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    df = pd.read_csv('../../data/professional_services/professional_services_transactions.csv')
    df['date'] = pd.to_datetime(df['date'])
    return df

df = load_data()

# ═══════════════════════════════════════════════════════════
# SIDEBAR NAVIGATION
# ═══════════════════════════════════════════════════════════

st.sidebar.title("📊 Professional Services Spend Analysis")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    ["📖 Context",
     "🏠 Executive Summary",
     "💸 Price Variance",
     "🔗 Vendor Consolidation",
     "⚠️ Supply Chain Volatility"]
)

st.sidebar.markdown("---")
st.sidebar.info(
    f"📈 Period: {df['date'].min().date()} → {df['date'].max().date()}\n\n"
    f"💰 Total Spend: ${df['amount'].sum()/1e6:.2f}M\n\n"
    f"📝 Transactions: {len(df):,}\n\n"
    f"🏢 Vendors: {df['vendor_name'].nunique()}"
)

st.sidebar.markdown("---")
st.sidebar.markdown("*Spend Analysis Dashboard - Supply4AI*")
st.sidebar.markdown("*Last Update: 2026-07-05*")

# ═══════════════════════════════════════════════════════════
# PAGE 0: CONTEXT
# ═══════════════════════════════════════════════════════════

if page == "📖 Context":
    st.title("📖 Context: Professional Services Consulting Firm")

    st.markdown("""
    ### About the Organization

    A mid-market professional services consulting firm providing strategy, operations, and technology consulting
    to Fortune 500 and mid-market clients. Annual revenue ~$50M with teams across Strategy, Operations, Technology,
    Finance, and HR departments.

    ### Spend Analysis: Scope & Methodology

    This analysis examines **851 transactions** (October 2025 - May 2026) representing **$2.91 million** in annual spend.

    **Categories Analyzed:**
    - Contractor/Consultant Labor (45%)
    - Software & SaaS Subscriptions (15%)
    - Travel & Logistics (6%)
    - Office & Facility (2%)
    - Professional Development (3%)
    - Recruitment & Staffing (28%)
    - Hardware & Equipment (1%)
    - Telecommunications (<1%)
    """)

    st.success("""
    ✓ **Key Finding**: 3 optimization opportunities can generate **$910,000 in annual savings** (31.2% of spend)
    without impacting service delivery, client quality, or team satisfaction.
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 1: EXECUTIVE SUMMARY
# ═══════════════════════════════════════════════════════════

elif page == "🏠 Executive Summary":
    st.title("🏠 Executive Summary")

    st.markdown("""
    ### 🎯 Analysis Overview

    This analysis examines 851 spend transactions from a professional services firm during 8 months (Oct 2025 - May 2026),
    representing $2.91 million in spend. We identified three distinct optimization opportunities:

    **Data Scope:**
    - 851 transactions (October 2025 - May 2026)
    - 89 vendors across 8 spend categories
    - $2.91M annual spend (projected)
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
            "$910,000",
            "+31.2% improvement"
        )

    with col3:
        st.metric(
            "Active Vendors",
            "89",
            "Fragmented base"
        )

    with col4:
        st.metric(
            "Risk Level",
            "🟠 MODERATE",
            "Action recommended"
        )

    st.markdown("---")

    st.markdown("""
    ### ❌ THE PROBLEM

    Professional services firms operate with high contractor and software licensing costs, creating 3 vulnerabilities:

    **1. Contractor Rate Variance (30.1% of spend - $880K opportunity)**

    Same contractor role purchased at rates varying 200-300% depending on engagement type (project vs retainer).
    Indicates lack of standardized rate cards and negotiated vendor agreements.

    **2. Software Licensing Fragmentation (0.22% of spend - $6.8K opportunity)**

    Multiple departments independently negotiate per-seat licenses instead of enterprise agreements,
    missing volume discounts and losing negotiation leverage.

    **3. Vendor Volatility (0.86% of spend - $28K inefficiency)**

    46 vendors show unpredictable ordering patterns (5-7x monthly variation) creating budget variance,
    staffing gaps, and emergency premium purchases.
    """)

    st.markdown("---")

    st.markdown("""
    ### ✓ THE SOLUTION

    Three prioritized actions generate **$910,000 in annual savings (31.2%)**:

    **1. Standardize Contractor Rates ($880K) — 60 days**

    Implement tiered rate cards by consultant level (senior, mid, junior) and engagement type (project, retainer, emergency).
    Consolidate with 3-5 preferred staffing vendors for volume discounts.

    **2. Enterprise Software Licensing ($7K) — 30 days**

    Negotiate enterprise agreements for Microsoft 365, Salesforce, Slack, Adobe, ServiceNow, GitHub.
    Consolidate all per-seat licenses under single organizational contracts.

    **3. Demand Forecasting ($28K) — 45 days**

    Implement quarterly staffing forecasts with top 10 volatile vendors.
    Negotiate minimum/maximum commitment agreements to stabilize costs.
    """)

    st.markdown("---")

    st.subheader("📊 Spend Distribution by Category")

    category_spend = df.groupby('service_category')['amount'].sum().reset_index()
    category_spend.columns = ['Category', 'Spend']
    category_spend = category_spend.sort_values('Spend', ascending=False)

    fig = px.pie(
        category_spend,
        values='Spend',
        names='Category',
        title='Annual Spend by Service Category'
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("⚠️ WHY THIS MATTERS")

    col_risk1, col_risk2 = st.columns(2)

    with col_risk1:
        st.error("""
        **❌ WITHOUT ACTION**

        Year 2 Spend: $3.8M
        (Cost creep +30%)

        Annual Inaction Cost: $1.2M
        """)

    with col_risk2:
        st.success("""
        **✓ WITH ACTION (90 days)**

        Year 2 Spend: $2.0M
        (Rate cards + consolidation)

        Annual Savings: $910K
        """)

# ═══════════════════════════════════════════════════════════
# PAGE 2: PRICE VARIANCE
# ═══════════════════════════════════════════════════════════

elif page == "💸 Price Variance":
    st.title("💸 Price Variance Analysis")
    st.metric("Savings Potential", "$880,000", "30.1% of spend")

    st.info("📊 Select a vendor below to see pricing variance, transaction count, and negotiation opportunity")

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

    st.subheader("📊 Transactions by Service Category")

    price_table = vendor_df.groupby('service_category').agg({
        'amount': ['min', 'max', 'mean', 'count', 'sum']
    }).round(0)

    price_table.columns = ['Min Price', 'Max Price', 'Avg Price', 'Transactions', 'Total Spend']
    price_table = price_table.sort_values('Total Spend', ascending=False)

    st.dataframe(price_table, use_container_width=True)

    st.markdown("---")

    st.success(f"""
    **✓ Recommendation: Standardize rates and consolidate volume**

    Current average rate: ${vendor_df['amount'].mean():,.0f}
    Best rate available: ${vendor_df['amount'].min():,.0f}
    Annual Savings Potential: ${(vendor_df['amount'].mean() - vendor_df['amount'].min()) * len(vendor_df):,.0f}
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 3: VENDOR CONSOLIDATION
# ═══════════════════════════════════════════════════════════

elif page == "🔗 Vendor Consolidation":
    st.title("🔗 Vendor Consolidation Opportunities")
    st.metric("Savings Potential", "$6,800", "0.22% of spend")

    st.warning("""
    **⚠️ Problem: Same vendors registered under different legal entities**

    Multiple departments contract separately with variants of the same parent company,
    missing volume consolidation discounts.
    """)

    st.markdown("---")

    st.subheader("📊 Top 20 Vendors by Spend")

    vendor_summary = df.groupby('vendor_name').agg({
        'amount': ['sum', 'count'],
        'service_category': 'nunique'
    }).round(0)

    vendor_summary.columns = ['Total Spend', 'Transactions', 'Categories']
    vendor_summary = vendor_summary.sort_values('Total Spend', ascending=False)
    vendor_summary['% of Total'] = (vendor_summary['Total Spend'] / df['amount'].sum() * 100).round(1)

    st.dataframe(vendor_summary.head(20), use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Case Study: ACCENTURE")

    st.info("""
    **📊 Variants Identified:**

    • Accenture: 18 orders, $60,000
    • Accenture LLC: 16 orders, $54,000

    **TOTAL: 34 orders, $114,000**
    """)

    st.success("""
    **✓ Consolidation Opportunity:**

    • Conservative discount (5%): $114,000 × 5% = **$5,700 savings**
    • Realistic discount (6%): $114,000 × 6% = **$6,840 savings**
    • Optimistic discount (8%): $114,000 × 8% = **$9,120 savings**
    """)

    st.markdown("---")

    st.subheader("📋 Implementation Plan: 30 Days")

    st.info("""
    **Week 1:** Data audit + vendor master reconciliation
    **Week 2:** Contract standardization + MSA preparation
    **Week 3:** Commercial negotiation
    **Week 4:** System implementation + process documentation
    """)

# ═══════════════════════════════════════════════════════════
# PAGE 4: SUPPLY CHAIN VOLATILITY
# ═══════════════════════════════════════════════════════════

elif page == "⚠️ Supply Chain Volatility":
    st.title("⚠️ Supply Chain Volatility & Planning Risk")
    st.metric("Inefficiency Cost", "$28,000", "Planning overhead reduction")

    st.error("""
    **⚠️ Problem: 37 vendors show high ordering volatility (5-7x monthly variation)**

    Unpredictable spending patterns create budget variance, staffing gaps, and force emergency purchases
    at premium rates.
    """)

    st.markdown("---")

    st.subheader("📊 Top 15 Most Volatile Vendors")

    volatility_df = pd.read_csv('../../data/professional_services/professional_services_volatility_analysis.csv')
    volatility_sorted = volatility_df.sort_values('volatility_score', ascending=False).head(15)

    volatility_display = volatility_sorted[['vendor_name', 'service_category', 'transactions', 'total_spend', 'monthly_orders_min', 'monthly_orders_max', 'volatility_score']].copy()
    volatility_display.columns = ['Vendor', 'Category', 'Transactions', 'Total Spend', 'Min Orders/Mo', 'Max Orders/Mo', 'Volatility Score']
    volatility_display['Total Spend'] = volatility_display['Total Spend'].apply(lambda x: f'${x:,.0f}')

    st.dataframe(volatility_display, use_container_width=True)

    st.markdown("---")

    st.subheader("🎯 Case Study: Interim Executive Partners")

    st.warning("""
    **⚠️ Volatility Pattern:**

    • Monthly orders: 1-6 (6x variation)
    • Total transactions: 16
    • Total spend: $52K
    • Problem: Project-dependent staffing creates budget uncertainty
    """)

    col1, col2 = st.columns(2)

    with col1:
        st.error("""
        **Scenario 1: Unpredictable Staffing**

        • Monthly swing: $3K to $18K
        • Budget variance: $15K/month
        • Annual forecast accuracy: 60%
        • Emergency premium cost: $5K-$8K/month
        """)

    with col2:
        st.success("""
        **Scenario 2: Forecast & Commit**

        • Quarterly forecast to vendor
        • Minimum/maximum commitment bands
        • Negotiate favorable rates
        • Annual savings: $10K-$15K
        """)

    st.markdown("---")

    st.subheader("🛡️ Mitigation Strategy: 45-60 Days")

    st.info("""
    **✓ Demand Forecasting & Commitment Agreements**

    1. Implement quarterly staffing forecasts (top 10 volatile vendors)
    2. Define minimum/maximum order bands (±20%)
    3. Negotiate volume commitment discounts
    4. Set up monthly reviews to adjust forecasts
    """)
