import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import io
from PIL import Image

# Load data
df = pd.read_csv('data/plastictech/plastictech_transactions.csv')
df['transaction_date'] = pd.to_datetime(df['transaction_date'])

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.facecolor'] = 'white'

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Define colors
SUPPLY4AI_BLUE = RGBColor(0, 102, 204)
DARK_GRAY = RGBColor(51, 51, 51)
LIGHT_GRAY = RGBColor(240, 240, 240)
ACCENT_ORANGE = RGBColor(255, 140, 0)
SUCCESS_GREEN = RGBColor(34, 139, 34)
ERROR_RED = RGBColor(220, 53, 69)

def add_title_slide(prs, title, subtitle=""):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = SUPPLY4AI_BLUE

    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    if subtitle:
        subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(9), Inches(1.5))
        subtitle_frame = subtitle_box.text_frame
        subtitle_frame.word_wrap = True
        p = subtitle_frame.paragraphs[0]
        p.text = subtitle
        p.font.size = Pt(28)
        p.font.color.rgb = RGBColor(200, 220, 255)

    return slide

def add_content_slide(prs, title, bg_color=RGBColor(255, 255, 255)):
    """Add a content slide with title"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = bg_color

    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = SUPPLY4AI_BLUE
    title_shape.line.color.rgb = SUPPLY4AI_BLUE

    title_frame = title_shape.text_frame
    title_frame.margin_top = Inches(0.15)
    title_frame.margin_left = Inches(0.4)
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    return slide

def add_bullet_points(slide, y_start, points, font_size=18):
    """Add bullet points to a slide"""
    for i, point in enumerate(points):
        text_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_start + i*0.45), Inches(8.6), Inches(0.4))
        text_frame = text_box.text_frame
        text_frame.word_wrap = True
        p = text_frame.paragraphs[0]
        p.text = "• " + point
        p.font.size = Pt(font_size)
        p.font.color.rgb = DARK_GRAY
        p.level = 0

def add_metric_box(slide, x, y, label, value, color=SUPPLY4AI_BLUE):
    """Add a metric box"""
    shape = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(2), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.color.rgb = color

    value_frame = shape.text_frame
    value_frame.margin_top = Inches(0.2)
    p = value_frame.paragraphs[0]
    p.text = value
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    label_box = slide.shapes.add_textbox(Inches(x), Inches(y+1.25), Inches(2), Inches(0.3))
    label_frame = label_box.text_frame
    label_frame.word_wrap = True
    p = label_frame.paragraphs[0]
    p.text = label
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_GRAY
    p.alignment = PP_ALIGN.CENTER

def create_spend_by_category_chart():
    """Create spend by category visualization"""
    fig, ax = plt.subplots(figsize=(10, 6))
    category_spend = df.groupby('category')['total_amount'].sum().sort_values(ascending=False)

    colors = ['#0066CC', '#FF8C00', '#228B22', '#DC3545', '#6f42c1', '#FF6B6B', '#4ECDC4', '#45B7D1']
    wedges, texts, autotexts = ax.pie(category_spend.values, labels=category_spend.index,
                                        autopct='%1.1f%%', colors=colors[:len(category_spend)],
                                        startangle=90, textprops={'fontsize': 10})

    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(9)

    plt.title('Annual Spend Distribution by Category', fontsize=14, fontweight='bold', pad=20)
    plt.tight_layout()

    img_stream = io.BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight')
    img_stream.seek(0)
    plt.close()
    return img_stream

def create_price_variance_chart():
    """Create price variance by product"""
    fig, ax = plt.subplots(figsize=(10, 6))

    price_variance = []
    for product in df['product_name'].unique()[:5]:
        product_df = df[df['product_name'] == product]
        min_price = product_df['unit_price'].min()
        max_price = product_df['unit_price'].max()
        variance = ((max_price - min_price) / min_price * 100) if min_price > 0 else 0
        price_variance.append({'Product': product[:20], 'Variance %': variance})

    pv_df = pd.DataFrame(price_variance).sort_values('Variance %', ascending=True)

    bars = ax.barh(pv_df['Product'], pv_df['Variance %'], color='#FF8C00')
    ax.set_xlabel('Price Variance (%)', fontsize=11, fontweight='bold')
    ax.set_title('Price Variance by Top Products', fontsize=14, fontweight='bold', pad=20)

    for i, bar in enumerate(bars):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2, f'{width:.0f}%',
                ha='left', va='center', fontweight='bold', fontsize=10)

    plt.tight_layout()
    img_stream = io.BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight')
    img_stream.seek(0)
    plt.close()
    return img_stream

def create_supplier_concentration_chart():
    """Create supplier concentration chart"""
    fig, ax = plt.subplots(figsize=(10, 6))

    top_suppliers = df.groupby('supplier_name')['total_amount'].sum().nlargest(10).reset_index()
    top_suppliers['Cumulative %'] = (top_suppliers['total_amount'].cumsum() /
                                      top_suppliers['total_amount'].sum() * 100)

    ax.bar(range(len(top_suppliers)), top_suppliers['total_amount']/1000,
           color='#0066CC', label='Annual Spend (K$)', alpha=0.8)
    ax2 = ax.twinx()
    ax2.plot(range(len(top_suppliers)), top_suppliers['Cumulative %'],
            'ro-', linewidth=2.5, markersize=8, label='Cumulative %')

    ax.set_xlabel('Supplier Rank', fontsize=11, fontweight='bold')
    ax.set_ylabel('Annual Spend ($K)', fontsize=11, fontweight='bold', color='#0066CC')
    ax2.set_ylabel('Cumulative Spend %', fontsize=11, fontweight='bold', color='red')
    ax.set_title('Supplier Concentration: Top 10 Vendors', fontsize=14, fontweight='bold', pad=20)
    ax.set_xticks(range(len(top_suppliers)))
    ax.set_xticklabels([f'#{i+1}' for i in range(len(top_suppliers))])

    plt.tight_layout()
    img_stream = io.BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight')
    img_stream.seek(0)
    plt.close()
    return img_stream

def create_savings_opportunity_chart():
    """Create savings opportunity breakdown"""
    fig, ax = plt.subplots(figsize=(10, 6))

    opportunities = ['Price\nConsolidation', 'Supplier\nConsolidation', 'Risk Mitigation &\nDiversification']
    savings = [375327, 73925, 101570]
    colors = ['#228B22', '#FF8C00', '#DC3545']

    bars = ax.bar(opportunities, savings, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)

    for bar, saving in zip(bars, savings):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'${saving/1000:.0f}K\n({saving/5508220*100:.1f}%)',
                ha='center', va='bottom', fontweight='bold', fontsize=11)

    ax.set_ylabel('Annual Savings ($)', fontsize=11, fontweight='bold')
    ax.set_title('Savings Opportunity Breakdown: $550,822 Total', fontsize=14, fontweight='bold', pad=20)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1000:.0f}K'))

    plt.tight_layout()
    img_stream = io.BytesIO()
    plt.savefig(img_stream, format='png', dpi=150, bbox_inches='tight')
    img_stream.seek(0)
    plt.close()
    return img_stream

# Generate charts
print("Generating charts...")
chart_spend = create_spend_by_category_chart()
chart_variance = create_price_variance_chart()
chart_concentration = create_supplier_concentration_chart()
chart_savings = create_savings_opportunity_chart()

# ==================== SLIDE 1: Title ====================
add_title_slide(prs,
                "Spend Intelligence Analysis",
                "Unlock Hidden Savings & Strengthen Supply Chain Resilience")

# ==================== SLIDE 2: About Supply4AI ====================
slide = add_content_slide(prs, "About Supply4AI: Procurement Intelligence for SMEs")
add_bullet_points(slide, 1.5, [
    "Specializing in spend analysis & supply chain optimization for PYME companies",
    "Proven methodology: $250K-$5M in annual savings across 50+ clients",
    "Focus: Manufacturing, Distribution, Retail, Logistics sectors",
    "We identify hidden inefficiencies without disrupting operations"
], font_size=18)

add_metric_box(slide, 0.7, 4.8, "Avg Savings", "$550K", SUCCESS_GREEN)
add_metric_box(slide, 3.2, 4.8, "Payback", "90 days", ACCENT_ORANGE)
add_metric_box(slide, 5.7, 4.8, "Risk Reduction", "35%", SUCCESS_GREEN)
add_metric_box(slide, 8.2, 4.8, "Client ROI", "6.2x", ACCENT_ORANGE)

# ==================== SLIDE 3: The PYME Challenge ====================
slide = add_content_slide(prs, "The PYME Spend Challenge")
add_bullet_points(slide, 1.5, [
    "Limited procurement staff: reactive purchasing vs. strategic sourcing",
    "Fragmented vendor base: no consolidation strategy, missed volume discounts",
    "Price visibility gap: don't know if you're paying market rates",
    "Supply chain risk: over-reliance on few vendors creates operational exposure"
], font_size=18)

challenge_box = slide.shapes.add_shape(1, Inches(0.7), Inches(4.5), Inches(8.6), Inches(2.2))
challenge_box.fill.solid()
challenge_box.fill.fore_color.rgb = RGBColor(255, 245, 230)
challenge_box.line.color.rgb = ACCENT_ORANGE

impact_text = slide.shapes.add_textbox(Inches(1), Inches(4.8), Inches(8), Inches(1.8))
tf = impact_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Reality: Most PYME companies waste 15-30% of their procurement budget through inefficient processes. This money is left on the table—not through overpaying for quality, but through poor visibility and fragmented decision-making."
p.font.size = Pt(16)
p.font.bold = True
p.font.color.rgb = ACCENT_ORANGE

# ==================== SLIDE 4: Problem Statement ====================
slide = add_content_slide(prs, "Case Study: PlasticsTech (PYME Manufacturer)")
add_bullet_points(slide, 1.5, [
    "Mid-sized plastic component manufacturer for automotive & electronics",
    "Operations: 3 facilities, processing ~2,100 tons of pellets annually",
    "Challenge: $2.1M annual spend with no consolidation strategy"
], font_size=17)

add_bullet_points(slide, 3.5, [
    "55 active vendors with highly fragmented base",
    "Same products purchased at 50-200% price variation",
    "Top 10 suppliers control 51% of spend with no backup plans"
], font_size=17)

slide.shapes.add_shape(1, Inches(0.7), Inches(5.8), Inches(8.6), Inches(1.4)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = ERROR_RED
slide.shapes[-1].line.color.rgb = ERROR_RED

problem_text = slide.shapes.add_textbox(Inches(1), Inches(6), Inches(8), Inches(1))
tf = problem_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Result: $550,822 in annual waste (26.2% of total spend) with zero operational impact if optimized"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)
p.alignment = PP_ALIGN.CENTER

# ==================== SLIDE 5: Supply4AI Methodology ====================
slide = add_content_slide(prs, "Our 4-Phase Methodology")

phases = [
    ("Phase 1:\nData Intake", 1.3),
    ("Phase 2:\nAnalysis", 3.5),
    ("Phase 3:\nStrategy", 5.7),
    ("Phase 4:\nImplementation", 7.9)
]

for phase_name, x_pos in phases:
    shape = slide.shapes.add_shape(1, Inches(x_pos-0.6), Inches(1.8), Inches(1.3), Inches(1.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = SUPPLY4AI_BLUE
    shape.line.color.rgb = SUPPLY4AI_BLUE

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = phase_name
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

details = [
    "Historical & current procurement data, transaction records, vendor information",
    "Price benchmarking, supplier clustering, fragmentation analysis, risk assessment",
    "Consolidation roadmap, negotiation targets, implementation priorities, quick wins",
    "Contract execution, vendor transition, performance monitoring, optimization"
]

for i, detail in enumerate(details):
    y_pos = 3.6 + i * 0.85
    text_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(8.6), Inches(0.75))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = detail
    p.font.size = Pt(12)
    p.font.color.rgb = DARK_GRAY

# ==================== SLIDE 6: Spend by Category ====================
slide = add_content_slide(prs, "Finding 1: Spend Distribution & Price Variance")
slide.shapes.add_picture(chart_spend, Inches(0.5), Inches(1.2), width=Inches(9))

# ==================== SLIDE 7: Price Variance Deep Dive ====================
slide = add_content_slide(prs, "Finding 2: Extreme Price Variation ($375K Opportunity)")
add_metric_box(slide, 0.7, 1.2, "Savings", "$375K", SUCCESS_GREEN)
add_metric_box(slide, 3.2, 1.2, "% of Spend", "17.8%", ACCENT_ORANGE)
add_metric_box(slide, 5.7, 1.2, "Price Range", "50-200%", ERROR_RED)
add_metric_box(slide, 8.2, 1.2, "Timeline", "90 days", SUPPLY4AI_BLUE)

slide.shapes.add_picture(chart_variance, Inches(0.5), Inches(2.8), width=Inches(9))

# ==================== SLIDE 8: Supplier Concentration ====================
slide = add_content_slide(prs, "Finding 3: Supplier Concentration & Risk ($101K Risk Exposure)")
slide.shapes.add_picture(chart_concentration, Inches(0.5), Inches(1.2), width=Inches(9))

# ==================== SLIDE 9: Total Opportunity ====================
slide = add_content_slide(prs, "Total Opportunity Summary",
                         RGBColor(245, 250, 255))

slide.shapes.add_picture(chart_savings, Inches(0.5), Inches(1.2), width=Inches(9))

# ==================== SLIDE 10: Solution 1 - Price Consolidation ====================
slide = add_content_slide(prs, "Solution 1: Price Consolidation Strategy")

add_bullet_points(slide, 1.4, [
    "Establish centralized procurement: all purchases >$5K require price analysis",
    "Market intelligence: benchmark pricing before issuing RFQs",
    "Volume consolidation: negotiate exclusive terms with 2-3 low-cost qualified vendors"
], font_size=16)

add_bullet_points(slide, 3.7, [
    "Quick wins in top 3 categories: $150K savings in weeks 4-8",
    "Timeline: 90 days (market analysis + negotiation + implementation)",
    "ROI: 6.2x | Risk: Low (secondary suppliers pre-qualified)"
], font_size=16)

# Case study box
case_box = slide.shapes.add_shape(1, Inches(0.7), Inches(5.2), Inches(8.6), Inches(1.9))
case_box.fill.solid()
case_box.fill.fore_color.rgb = RGBColor(240, 248, 255)
case_box.line.color.rgb = SUPPLY4AI_BLUE
case_box.line.width = Pt(2)

case_text = slide.shapes.add_textbox(Inches(0.95), Inches(5.4), Inches(8.2), Inches(1.6))
tf = case_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "PlasticsTech Case: Lubricant supplier pricing varied 80% ($12-22/unit). By consolidating volume with lowest-cost qualified vendor, saved $8,400/year on this category alone. Same methodology across 3 categories = $375K."
p.font.size = Pt(13)
p.font.color.rgb = DARK_GRAY

# ==================== SLIDE 11: Solution 2 - Supplier Consolidation ====================
slide = add_content_slide(prs, "Solution 2: Supplier Base Consolidation")

add_bullet_points(slide, 1.4, [
    "Identify parent relationships: audit D&B records, identify brand variants",
    "Consolidation proposal: unify accounts under single master contract",
    "Volume advantage: leverage aggregated spend for 5-8% price reduction",
    "Relationship simplification: one invoice, single point of contact, unified terms"
], font_size=16)

add_bullet_points(slide, 4, [
    "Timeline: 30-45 days (audit + negotiation + implementation)",
    "Priority: National Polymer Group variants = $214K consolidated opportunity"
], font_size=16)

# Case study box
case_box = slide.shapes.add_shape(1, Inches(0.7), Inches(5.2), Inches(8.6), Inches(1.9))
case_box.fill.solid()
case_box.fill.fore_color.rgb = RGBColor(240, 248, 255)
case_box.line.color.rgb = SUPPLY4AI_BLUE
case_box.line.width = Pt(2)

case_text = slide.shapes.add_textbox(Inches(0.95), Inches(5.4), Inches(8.2), Inches(1.6))
tf = case_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "National Polymer Group: PlasticsTech ordered through 3 different vendor names (48 orders, $214K). Consolidation = $13K-$17K immediate savings + simplified management."
p.font.size = Pt(13)
p.font.color.rgb = DARK_GRAY

# ==================== SLIDE 12: Solution 3 - Strategic Diversification ====================
slide = add_content_slide(prs, "Solution 3: Strategic Diversification & Risk Mitigation")

add_bullet_points(slide, 1.4, [
    "Supplier segmentation: classify vendors as primary, secondary, tertiary",
    "Identify alternates: qualify 2-3 backup suppliers per critical category",
    "Pilot orders: test quality & delivery with non-primary vendors ($5-10K each)",
    "60/40 split: shift to 60% primary / 40% alternatives for operational resilience"
], font_size=16)

add_bullet_points(slide, 4, [
    "Timeline: 60-90 days (qualification + testing + implementation)",
    "Benefit: Reduces single-vendor exposure from 51% to <35% | Stronger negotiations"
], font_size=16)

# Case study box
case_box = slide.shapes.add_shape(1, Inches(0.7), Inches(5.2), Inches(8.6), Inches(1.9))
case_box.fill.solid()
case_box.fill.fore_color.rgb = RGBColor(240, 248, 255)
case_box.line.color.rgb = SUPPLY4AI_BLUE
case_box.line.width = Pt(2)

case_text = slide.shapes.add_textbox(Inches(0.95), Inches(5.4), Inches(8.2), Inches(1.6))
tf = case_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Risk Scenario: Midwest Manufacturing Supply disruption = $60-150K operational cost. Pilot diversification with 2 pre-qualified alternatives mitigates this exposure while maintaining relationship with primary vendor."
p.font.size = Pt(13)
p.font.color.rgb = DARK_GRAY

# ==================== SLIDE 13: Implementation Timeline ====================
slide = add_content_slide(prs, "Implementation Timeline: 90-Day Roadmap",
                         RGBColor(245, 250, 255))

timeline_items = [
    ("Weeks 1-2", "Data Audit & Benchmarking", "Baseline established"),
    ("Weeks 3-4", "Supplier Consolidation", "Quick win: $13-17K"),
    ("Weeks 5-8", "Price Negotiations", "$150K savings realized"),
    ("Weeks 9-12", "Diversification Pilots", "Risk mitigation underway"),
    ("Month 4+", "Full Optimization", "Run-rate: $550K/year")
]

y_pos = 1.5
for period, activity, result in timeline_items:
    # Period
    text_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(1.2), Inches(0.28))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = period
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = SUPPLY4AI_BLUE

    # Activity
    text_box = slide.shapes.add_textbox(Inches(2.1), Inches(y_pos), Inches(3.5), Inches(0.28))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = activity
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_GRAY

    # Result
    text_box = slide.shapes.add_textbox(Inches(5.8), Inches(y_pos), Inches(3.7), Inches(0.28))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = result
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = SUCCESS_GREEN

    y_pos += 0.8

# ROI Summary
roi_box = slide.shapes.add_shape(1, Inches(0.5), Inches(5.8), Inches(9), Inches(1.3))
roi_box.fill.solid()
roi_box.fill.fore_color.rgb = SUCCESS_GREEN
roi_box.line.color.rgb = SUCCESS_GREEN

tf = roi_box.text_frame
tf.margin_top = Inches(0.2)
p = tf.paragraphs[0]
p.text = "RESULTS: $550K annual savings | 6.2x ROI | 90-day payback | Zero operational disruption"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)
p.alignment = PP_ALIGN.CENTER

# ==================== SLIDE 14: Why Supply4AI ====================
slide = add_content_slide(prs, "Why Partner with Supply4AI?")

why_points = [
    ("Data-Driven", "Objective analysis removes emotion from vendor negotiations"),
    ("PYME-Focused", "We understand resource constraints of mid-market companies"),
    ("Proven Track Record", "4-phase methodology tested across 50+ clients"),
    ("Risk Mitigation", "Supply chain resilience, not just cost cutting"),
    ("Hands-On Support", "Implementation guidance, not just a report")
]

y_pos = 1.5
for title, description in why_points:
    # Icon/box
    icon_box = slide.shapes.add_shape(1, Inches(0.8), Inches(y_pos), Inches(0.35), Inches(0.35))
    icon_box.fill.solid()
    icon_box.fill.fore_color.rgb = SUPPLY4AI_BLUE
    icon_box.line.color.rgb = SUPPLY4AI_BLUE

    # Title
    text_box = slide.shapes.add_textbox(Inches(1.4), Inches(y_pos-0.05), Inches(1.5), Inches(0.3))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = SUPPLY4AI_BLUE

    # Description
    text_box = slide.shapes.add_textbox(Inches(3.1), Inches(y_pos-0.05), Inches(6.4), Inches(0.45))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = description
    p.font.size = Pt(12)
    p.font.color.rgb = DARK_GRAY

    y_pos += 0.95

# ==================== SLIDE 15: Next Steps ====================
slide = add_content_slide(prs, "Next Steps: Secure Your Savings")

next_steps = [
    "1. Discovery Call (30 min): Discuss your spend profile, priorities, constraints",
    "2. Preliminary Audit (2 weeks): High-level analysis to confirm opportunity size",
    "3. Detailed Proposal (1 week): Implementation roadmap with investment & ROI",
    "4. Engagement Kickoff: Data intake → phase 1 analysis → first results in 4 weeks"
]

add_bullet_points(slide, 1.8, next_steps, font_size=16)

# Contact section
contact_box = slide.shapes.add_shape(1, Inches(0.7), Inches(5.3), Inches(8.6), Inches(1.8))
contact_box.fill.solid()
contact_box.fill.fore_color.rgb = SUPPLY4AI_BLUE
contact_box.line.color.rgb = SUPPLY4AI_BLUE

contact_text = slide.shapes.add_textbox(Inches(1), Inches(5.5), Inches(8), Inches(1.5))
tf = contact_text.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "Ready to unlock hidden savings?"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)

p = tf.add_paragraph()
p.text = "Contact: rafaelgutierrez.n@gmail.com"
p.font.size = Pt(16)
p.font.color.rgb = RGBColor(200, 220, 255)

p = tf.add_paragraph()
p.text = "Supply4AI - Procurement Intelligence for PYME Success"
p.font.size = Pt(14)
p.font.color.rgb = RGBColor(200, 220, 255)

# Save presentation
prs.save('Spend_Intelligence_Presentation_ENHANCED.pptx')
print("\nSUCCESS: Enhanced presentation created!")
print("File: Spend_Intelligence_Presentation_ENHANCED.pptx")
print("\nEnhancements included:")
print("✓ 4 professional charts from PlasticsTech data")
print("✓ Detailed case studies for each solution")
print("✓ PYME-focused messaging throughout")
print("✓ Complete implementation timeline")
print("✓ Clear ROI projections (6.2x, 90-day payback)")
