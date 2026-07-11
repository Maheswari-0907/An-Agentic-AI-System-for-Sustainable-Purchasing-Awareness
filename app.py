import streamlit as st

st.set_page_config(
    page_title="EcoWise AI",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Data — swap these for real values once the backend is wired up
# ---------------------------------------------------------------------------

AI_MODEL = {"Provider": "Google Gemini", "Model": "gemini-2.5-flash"}
EMBEDDINGS = {"Model": "all-MiniLM-L6-v2", "Vector DB": "FAISS"}
ARCHITECTURE = {"Type": "Multi-agent (CrewAI)", "Version": "1.0.0"}

STATS = {
    "Products analyzed": 0,
    "Reports generated": 0,
    "Alternatives suggested": 0,
    "Certifications verified": 0,
}

PIPELINE = [
    ("Planner agent", "Reads the request and builds the task plan"),
    ("Product research agent", "Collects product, brand, and materials data"),
    ("Validation & fact-check agent", "Verifies certifications, flags greenwashing"),
    ("Sustainability analysis agent", "Scores impact: carbon, plastic, water, recyclability"),
    ("Comparison agent", "Ranks against similar products in category"),
    ("Recommendation agent", "Suggests eco-friendly, budget-matched alternatives"),
    ("Education agent", "Explains the score and shares buying tips"),
    ("Report generation agent", "Compiles the final sustainability report"),
]

NAV_ITEMS = [
    "Dashboard",
    "Analyze product",
    "Agent pipeline",
    "Reports",
    "Comparisons",
    "Analytics",
    "Settings",
]

# ---------------------------------------------------------------------------
# Minimal styling to keep the built-in Streamlit look but tighten it up
# ---------------------------------------------------------------------------

st.markdown(
    """
    <style>
    .block-container { padding-top: 2rem; }
    .ew-card {
        border: 1px solid rgba(49, 51, 63, 0.15);
        border-radius: 10px;
        padding: 14px 16px;
        height: 100%;
    }
    .ew-card h4 { margin: 0 0 8px 0; font-size: 0.95rem; }
    .ew-card p { margin: 0; font-size: 0.85rem; color: rgba(49, 51, 63, 0.7); }
    .ew-step {
        display: flex;
        gap: 12px;
        padding: 10px 0;
        border-bottom: 1px solid rgba(49, 51, 63, 0.08);
    }
    .ew-step:last-child { border-bottom: none; }
    .ew-step-num {
        flex-shrink: 0;
        width: 26px;
        height: 26px;
        border-radius: 50%;
        border: 1px solid rgba(49, 51, 63, 0.25);
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.8rem;
        color: rgba(49, 51, 63, 0.7);
    }
    .ew-step-title { font-weight: 600; font-size: 0.9rem; margin-bottom: 2px; }
    .ew-step-desc { font-size: 0.82rem; color: rgba(49, 51, 63, 0.65); }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------

with st.sidebar:
    st.markdown("### 🌿 EcoWise AI")
    choice = st.radio("Navigation", NAV_ITEMS, index=0, label_visibility="collapsed")

# ---------------------------------------------------------------------------
# Main dashboard
# ---------------------------------------------------------------------------

st.title("🌿 EcoWise AI")
st.caption("Multi-agent sustainability research and recommendation platform")

# Overview cards
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(
        f"""<div class="ew-card"><h4>AI model</h4>
        <p>Provider: {AI_MODEL['Provider']}</p>
        <p>Model: {AI_MODEL['Model']}</p></div>""",
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        f"""<div class="ew-card"><h4>Embeddings</h4>
        <p>Model: {EMBEDDINGS['Model']}</p>
        <p>Vector DB: {EMBEDDINGS['Vector DB']}</p></div>""",
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        f"""<div class="ew-card"><h4>Architecture</h4>
        <p>Type: {ARCHITECTURE['Type']}</p>
        <p>Version: {ARCHITECTURE['Version']}</p></div>""",
        unsafe_allow_html=True,
    )

st.write("")

# Stats
stat_cols = st.columns(len(STATS))
for c, (label, value) in zip(stat_cols, STATS.items()):
    c.metric(label, value)

if all(v == 0 for v in STATS.values()):
    st.warning("No product analyzed yet. Enter a product name or barcode to run the pipeline.")

st.write("")

# Product input (wire this up to your CrewAI backend)
with st.expander("Analyze a product", expanded=False):
    with st.form("analyze_form"):
        product_name = st.text_input("Product name", placeholder="e.g. Laundry detergent")
        barcode = st.text_input("Barcode (optional)")
        budget = st.number_input("Budget (₹, optional)", min_value=0, value=0, step=50)
        preferences = st.multiselect(
            "Preferences", ["Plastic-free", "Vegan", "Recyclable", "Locally made"]
        )
        submitted = st.form_submit_button("Run pipeline")
        if submitted:
            st.info("Pipeline not yet connected — wire this up to your CrewAI backend.")

st.write("")

# Agent pipeline
st.subheader("Agent pipeline")
for i, (title, desc) in enumerate(PIPELINE, start=1):
    st.markdown(
        f"""
        <div class="ew-step">
            <div class="ew-step-num">{i}</div>
            <div>
                <div class="ew-step-title">{title}</div>
                <div class="ew-step-desc">{desc}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
