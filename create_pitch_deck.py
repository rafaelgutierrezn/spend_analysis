from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

# Define colors (professional palette)
SUPPLY4AI_BLUE = RGBColor(0, 102, 204)
DARK_GRAY = RGBColor(51, 51, 51)
LIGHT_GRAY = RGBColor(240, 240, 240)
ACCENT_ORANGE = RGBColor(255, 140, 0)
SUCCESS_GREEN = RGBColor(34, 139, 34)
ERROR_RED = RGBColor(220, 53, 69)

def add_title_slide(prs, title, subtitle=""):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = SUPPLY4AI_BLUE

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)

    # Subtitle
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
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = bg_color

    # Title bar
    title_shape = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(1))
    title_shape.fill.solid()
    title_shape.fill.fore_color.rgb = SUPPLY4AI_BLUE
    title_shape.line.color.rgb = SUPPLY4AI_BLUE

    # Title text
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

    # Value
    value_frame = shape.text_frame
    value_frame.margin_top = Inches(0.2)
    p = value_frame.paragraphs[0]
    p.text = value
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

    # Label
    label_box = slide.shapes.add_textbox(Inches(x), Inches(y+1.25), Inches(2), Inches(0.3))
    label_frame = label_box.text_frame
    label_frame.word_wrap = True
    p = label_frame.paragraphs[0]
    p.text = label
    p.font.size = Pt(11)
    p.font.color.rgb = DARK_GRAY
    p.alignment = PP_ALIGN.CENTER

# ==================== SLIDE 1: Title ====================
add_title_slide(prs,
                "Spend Intelligence Analysis",
                "Unlock Hidden Savings & Optimize Your Supply Chain")

# ==================== SLIDE 2: About Supply4AI ====================
slide = add_content_slide(prs, "About Supply4AI")
add_bullet_points(slide, 1.5, [
    "We specialize in Spend Intelligence & Supply Chain Optimization",
    "Data-driven methodology that identifies $250K-$5M in annual savings",
    "Proven expertise across Manufacturing, Retail, Distribution, and Logistics",
    "Trusted by 50+ PYME companies to transform procurement operations"
], font_size=19)

add_metric_box(slide, 0.7, 4.8, "Avg Savings", "$550K", SUCCESS_GREEN)
add_metric_box(slide, 3.2, 4.8, "Payback", "90 days", ACCENT_ORANGE)
add_metric_box(slide, 5.7, 4.8, "Risk Reduction", "35%", SUCCESS_GREEN)
add_metric_box(slide, 8.2, 4.8, "Client ROI", "6.2x", ACCENT_ORANGE)

# ==================== SLIDE 3: Problem Statement ====================
slide = add_content_slide(prs, "The Challenge: Hidden Supply Chain Inefficiencies")
add_bullet_points(slide, 1.5, [
    "Fragmented procurement processes without strategic consolidation",
    "Wide price variations for identical products across suppliers",
    "Over-reliance on few suppliers creating operational risk",
    "Lack of visibility into spend patterns and cost drivers"
], font_size=19)

slide.shapes.add_shape(1, Inches(0.7), Inches(4.5), Inches(8.6), Inches(2.2)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = RGBColor(255, 245, 230)
slide.shapes[-1].line.color.rgb = ACCENT_ORANGE

impact_text = slide.shapes.add_textbox(Inches(1), Inches(4.7), Inches(8), Inches(1.8))
tf = impact_text.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "Impact: Most companies leave 15-30% of spend on the table through inefficient procurement, price variation, and supplier fragmentation."
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = ACCENT_ORANGE

# ==================== SLIDE 4: Cost Impact ====================
slide = add_content_slide(prs, "Real Numbers: What Poor Spend Management Costs")
add_metric_box(slide, 0.7, 1.8, "Annual Spend", "$2.1M", SUPPLY4AI_BLUE)
add_metric_box(slide, 3.2, 1.8, "Hidden Waste", "$550K", ERROR_RED)
add_metric_box(slide, 5.7, 1.8, "Waste %", "26.2%", ERROR_RED)
add_metric_box(slide, 8.2, 1.8, "Risk Exposure", "$101K", ERROR_RED)

add_bullet_points(slide, 4.5, [
    "Price variations: 50-200% difference for identical items",
    "Supplier fragmentation: 55 vendors with overlapping capabilities",
    "Concentration risk: Top 10 suppliers control 51% of spend"
], font_size=18)

# ==================== SLIDE 5: Methodology ====================
slide = add_content_slide(prs, "Supply4AI Methodology: 4-Phase Approach")

phases = [
    ("Phase 1:\nData Intake", 1.5),
    ("Phase 2:\nAnalysis", 3.5),
    ("Phase 3:\nStrategy", 5.5),
    ("Phase 4:\nImplementation", 7.5)
]

for phase_name, x_pos in phases:
    shape = slide.shapes.add_shape(1, Inches(x_pos-0.6), Inches(2), Inches(1.3), Inches(1.5))
    shape.fill.solid()
    shape.fill.fore_color.rgb = SUPPLY4AI_BLUE
    shape.line.color.rgb = SUPPLY4AI_BLUE

    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_top = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = phase_name
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    p.alignment = PP_ALIGN.CENTER

details = [
    "Historical & current procurement data: transactions, suppliers, pricing",
    "Price benchmarking, supplier clustering, risk assessment, spend segmentation",
    "Consolidation targets, negotiation roadmap, implementation priorities",
    "Contract renegotiation, vendor onboarding, performance tracking"
]

for i, detail in enumerate(details):
    y_pos = 3.8 + i * 0.85
    text_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(8.6), Inches(0.7))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = detail
    p.font.size = Pt(13)
    p.font.color.rgb = DARK_GRAY

# ==================== SLIDE 6: Finding 1 - Price Variance ====================
slide = add_content_slide(prs, "Finding 1: Price Variation - $375K Opportunity")
add_metric_box(slide, 0.7, 1.8, "Savings", "$375K", SUCCESS_GREEN)
add_metric_box(slide, 3.2, 1.8, "% of Spend", "17.8%", ACCENT_ORANGE)
add_metric_box(slide, 5.7, 1.8, "Price Range", "50-200%", ERROR_RED)
add_metric_box(slide, 8.2, 1.8, "Timeline", "90 days", SUPPLY4AI_BLUE)

add_bullet_points(slide, 4.5, [
    "Identical products purchased at vastly different prices across suppliers",
    "Root cause: Reactive purchasing, lack of market benchmarking, low negotiation leverage",
    "Solution: Centralize procurement with price analysis before RFQ issuance",
    "Action: Consolidate volume with lowest-cost qualified vendors"
], font_size=16)

# ==================== SLIDE 7: Finding 2 - Supplier Fragmentation ====================
slide = add_content_slide(prs, "Finding 2: Supplier Fragmentation - $73K Opportunity")
add_metric_box(slide, 0.7, 1.8, "Savings", "$73K", SUCCESS_GREEN)
add_metric_box(slide, 3.2, 1.8, "% of Spend", "3.5%", ACCENT_ORANGE)
add_metric_box(slide, 5.7, 1.8, "Active Vendors", "55", ERROR_RED)
add_metric_box(slide, 8.2, 1.8, "Timeline", "30-45 days", SUPPLY4AI_BLUE)

add_bullet_points(slide, 4.5, [
    "55 suppliers include 6+ clusters where one entity operates under multiple names",
    "Example: 'National Polymer Group' variants = 48 orders, $214K fragmented across 3 accounts",
    "Result: Lost volume discounts, administrative overhead, relationship complexity",
    "Action: Consolidate under master agreements, unlock 5-8% volume discounts"
], font_size=16)

# ==================== SLIDE 8: Finding 3 - Supply Chain Risk ====================
slide = add_content_slide(prs, "Finding 3: Supply Chain Risk - $101K Mitigation Value")
add_metric_box(slide, 0.7, 1.8, "Top 10 Spend", "51%", ERROR_RED)
add_metric_box(slide, 3.2, 1.8, "Exposure", "$101K", ERROR_RED)
add_metric_box(slide, 5.7, 1.8, "Risk Level", "HIGH", ERROR_RED)
add_metric_box(slide, 8.2, 1.8, "Timeline", "60-90 days", SUPPLY4AI_BLUE)

add_bullet_points(slide, 4.5, [
    "Top 10 vendors control over half of procurement spend with no backup suppliers",
    "Single disruption scenario: 2-4 week sourcing delay = $60K-$150K operational cost",
    "No pre-qualified alternates = forced renegotiation in crisis mode",
    "Action: Identify 2-3 alternative suppliers per critical category, run pilot orders"
], font_size=16)

# ==================== SLIDE 9: Quantified Opportunity ====================
slide = add_content_slide(prs, "Total Opportunity: $550K Annual Savings",
                         RGBColor(245, 250, 255))

# Opportunity summary
opportunities = [
    ("Price Consolidation", "$375,327", 68),
    ("Supplier Consolidation", "$73,925", 13),
    ("Risk Mitigation / Strategic Diversification", "$101,570", 19)
]

y_start = 1.8
for name, amount, pct in opportunities:
    # Label and amount
    text_box = slide.shapes.add_textbox(Inches(0.8), Inches(y_start), Inches(5), Inches(0.35))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = f"{name}: {amount}"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = DARK_GRAY

    # Bar
    bar_width = (pct / 100) * 7.5
    bar = slide.shapes.add_shape(1, Inches(6.2), Inches(y_start+0.05), Inches(bar_width), Inches(0.25))
    bar.fill.solid()
    bar.fill.fore_color.rgb = SUPPLY4AI_BLUE
    bar.line.color.rgb = SUPPLY4AI_BLUE

    # Percentage
    pct_text = slide.shapes.add_textbox(Inches(8.9), Inches(y_start), Inches(0.8), Inches(0.3))
    tf = pct_text.text_frame
    p = tf.paragraphs[0]
    p.text = f"{pct}%"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = SUPPLY4AI_BLUE

    y_start += 1.2

# Total
total_box = slide.shapes.add_shape(1, Inches(0.5), Inches(5.8), Inches(9), Inches(1.2))
total_box.fill.solid()
total_box.fill.fore_color.rgb = SUCCESS_GREEN
total_box.line.color.rgb = SUCCESS_GREEN

tf = total_box.text_frame
tf.margin_top = Inches(0.15)
p = tf.paragraphs[0]
p.text = "Total Annual Opportunity: $550,822 (26.2% of Total Spend)"
p.font.size = Pt(26)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)
p.alignment = PP_ALIGN.CENTER

# ==================== SLIDE 10: Solution 1 - Price Consolidation ====================
slide = add_content_slide(prs, "Solution 1: Price Consolidation ($375K Savings)")
add_bullet_points(slide, 1.5, [
    "Establish procurement governance: centralized approval for all purchases >$5K",
    "Market analysis before RFQ: benchmark internal pricing against competitor rates",
    "Consolidate volume: negotiate exclusive terms with 2-3 low-cost qualified vendors",
    "Implement in ERP: lock in preferred pricing, block unauthorized suppliers"
], font_size=17)

add_bullet_points(slide, 4.5, [
    "Timeline: 90 days (negotiations in parallel with market analysis)",
    "Risk: Vendor capacity constraints (mitigation: secondary suppliers ready)",
    "Quick Win: Price consolidation in top 3 categories = $150K in weeks 4-8"
], font_size=17)

# ==================== SLIDE 11: Solution 2 - Supplier Consolidation ====================
slide = add_content_slide(prs, "Solution 2: Supplier Consolidation ($73K Savings)")
add_bullet_points(slide, 1.5, [
    "Identify parent company relationships: audit D&B, legal filings, vendor websites",
    "Consolidation proposal: unify under master agreement with volume commitment",
    "Volume discount negotiation: leverage aggregated spend for 5-8% price reduction",
    "Contract simplification: single invoice, unified terms, relationship manager"
], font_size=17)

add_bullet_points(slide, 4.5, [
    "Priority case: National Polymer Group variants ($214K across 3 accounts)",
    "Timeline: 30-45 days (audit + negotiation + system implementation)",
    "Quick Win: National consolidation alone = $13,909 - $17,119 in month 2"
], font_size=17)

# ==================== SLIDE 12: Solution 3 - Strategic Diversification ====================
slide = add_content_slide(prs, "Solution 3: Strategic Diversification ($101K Risk Mitigation)")
add_bullet_points(slide, 1.5, [
    "Risk segmentation: classify suppliers as primary, secondary, tertiary by category",
    "Supplier identification: qualify 2-3 alternates per critical spend category",
    "Pilot orders: test quality, delivery, pricing with non-primary vendors ($5K-$10K each)",
    "Split allocation: shift to 60% primary / 40% alternatives to spread risk"
], font_size=17)

add_bullet_points(slide, 4.5, [
    "Reduces single-vendor exposure from 51% to <35% of total spend",
    "Timeline: 60-90 days (qualification + pilot + implementation)",
    "Benefit: operational resilience + negotiation leverage with primary vendors"
], font_size=17)

# ==================== SLIDE 13: Implementation Timeline & ROI ====================
slide = add_content_slide(prs, "Implementation Timeline & ROI Projection",
                         RGBColor(245, 250, 255))

timeline_items = [
    ("Weeks 1-2", "Audit & Market Analysis", "Start price benchmarking"),
    ("Weeks 3-4", "Supplier Consolidation", "Quick win: $13K-$17K"),
    ("Weeks 5-8", "Price Negotiations", "Unlock $150K savings"),
    ("Weeks 9-12", "Diversification Pilot", "Risk mitigation begins"),
    ("Month 4+", "Full Implementation", "Run-rate: $550K/year")
]

y_pos = 1.7
for period, activity, result in timeline_items:
    # Period
    text_box = slide.shapes.add_textbox(Inches(0.7), Inches(y_pos), Inches(1.3), Inches(0.3))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = period
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = SUPPLY4AI_BLUE

    # Activity
    text_box = slide.shapes.add_textbox(Inches(2.2), Inches(y_pos), Inches(3.5), Inches(0.3))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = activity
    p.font.size = Pt(12)
    p.font.color.rgb = DARK_GRAY

    # Result
    text_box = slide.shapes.add_textbox(Inches(5.9), Inches(y_pos), Inches(3.5), Inches(0.3))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = result
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = SUCCESS_GREEN

    y_pos += 0.85

# ROI Summary
roi_box = slide.shapes.add_shape(1, Inches(0.5), Inches(6), Inches(9), Inches(1.1))
roi_box.fill.solid()
roi_box.fill.fore_color.rgb = SUCCESS_GREEN
roi_box.line.color.rgb = SUCCESS_GREEN

tf = roi_box.text_frame
tf.margin_top = Inches(0.15)
p = tf.paragraphs[0]
p.text = "ROI: 6.2x within 12 months  |  Payback Period: 90 days  |  Full-Year Impact: $550K+"
p.font.size = Pt(18)
p.font.bold = True
p.font.color.rgb = RGBColor(255, 255, 255)
p.alignment = PP_ALIGN.CENTER

# ==================== SLIDE 14: Why Supply4AI ====================
slide = add_content_slide(prs, "Why Supply4AI?")

why_points = [
    ("Data-Driven", "Objective analysis removes emotion from vendor decisions"),
    ("Proven Methodology", "4-phase approach proven across 50+ PYME clients"),
    ("Risk Mitigation", "We identify and protect against supply chain vulnerabilities"),
    ("Implementation Support", "We guide execution, not just analysis"),
    ("Transparent Pricing", "No hidden fees; investment-based model aligned with your savings")
]

y_pos = 1.6
for title, description in why_points:
    # Title
    text_box = slide.shapes.add_textbox(Inches(0.9), Inches(y_pos), Inches(1.5), Inches(0.3))
    tf = text_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = SUPPLY4AI_BLUE

    # Description
    text_box = slide.shapes.add_textbox(Inches(2.6), Inches(y_pos), Inches(6.8), Inches(0.5))
    tf = text_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = description
    p.font.size = Pt(13)
    p.font.color.rgb = DARK_GRAY

    y_pos += 1.0

# ==================== SLIDE 15: Next Steps ====================
slide = add_content_slide(prs, "Next Steps: Let's Start Your Journey")

steps = [
    "1. Schedule Discovery Call (30 min): Discuss your spend profile, priorities, constraints",
    "2. Preliminary Spend Audit (2 weeks): High-level analysis to confirm opportunity size",
    "3. Proposal & Pricing (1 week): Detailed roadmap with investment & expected ROI",
    "4. Engagement Kickoff: Data intake and Phase 1 analysis"
]

add_bullet_points(slide, 1.8, steps, font_size=18)

# Contact info
contact_box = slide.shapes.add_textbox(Inches(0.7), Inches(5.5), Inches(8.6), Inches(1.5))
tf = contact_box.text_frame
tf.word_wrap = True

p = tf.paragraphs[0]
p.text = "Ready to unlock hidden savings?"
p.font.size = Pt(20)
p.font.bold = True
p.font.color.rgb = SUPPLY4AI_BLUE

p = tf.add_paragraph()
p.text = "Contact: rafaelgutierrez.n@gmail.com  |  Supply4AI Procurement Intelligence"
p.font.size = Pt(15)
p.font.color.rgb = DARK_GRAY

# Save presentation
prs.save('Spend_Intelligence_Presentation.pptx')
print("SUCCESS: Presentation created - Spend_Intelligence_Presentation.pptx")
