"""Website-grade Fintech UI/UX application for AI-Based Credit Scoring & Risk Prediction."""

import math
import altair as alt
import pandas as pd
import streamlit as st

from credit_utils import (
    ATTRIBUTE_SCHEMA,
    FEATURE_ORDER,
    OUTPUTS_ROOT,
    SAMPLE_PROFILES,
    SECTIONS,
    generate_prediction_csv,
    generate_prediction_pdf,
    load_artifacts,
    predict_credit_risk,
)

PROJECT_TITLE = "CreditLens AI"
PROJECT_SUBTITLE = "Credit Scoring & Risk Prediction Platform"

st.set_page_config(
    page_title=f"{PROJECT_TITLE} — {PROJECT_SUBTITLE}",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap');

:root {
    --bg-canvas: #F4F6FA;
    --surface: #FFFFFF;
    --surface-muted: #F8FAFC;
    --navy-950: #0B132B;
    --navy-900: #0F172A;
    --blue-700: #1D4ED8;
    --blue-600: #2563EB;
    --blue-50: #EFF6FF;
    --border: #E2E8F0;
    --border-strong: #CBD5E1;
    --text-primary: #0F172A;
    --text-secondary: #475569;
    --emerald-700: #047857;
    --emerald-600: #059669;
    --emerald-50: #ECFDF5;
    --crimson-700: #B91C1C;
    --crimson-600: #DC2626;
    --crimson-50: #FEF2F2;
    --amber-700: #B45309;
    --amber-50: #FFFBEB;
}

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: var(--text-primary);
    background-color: var(--bg-canvas);
}

/* Hide default Streamlit boilerplate chrome for a hand-crafted website feel */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header[data-testid="stHeader"] {
    background: rgba(244, 246, 250, 0.85);
    backdrop-filter: blur(8px);
    height: 2.6rem;
}

.block-container {
    max-width: 1320px;
    padding-top: 1.1rem;
    padding-bottom: 3rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Custom Brand Sidebar Rail */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B132B 0%, #111C3D 100%);
    border-right: 1px solid #1E293B;
}
section[data-testid="stSidebar"] * {
    color: #E2E8F0;
}
section[data-testid="stSidebar"] .sidebar-brand {
    padding: 0.4rem 0.25rem 0.9rem 0.25rem;
    border-bottom: 1px solid rgba(148, 163, 184, 0.2);
    margin-bottom: 0.9rem;
}
section[data-testid="stSidebar"] .brand-title {
    font-size: 1.2rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #FFFFFF;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
section[data-testid="stSidebar"] .brand-sub {
    font-size: 0.78rem;
    color: #94A3B8;
    margin-top: 0.2rem;
}
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 0.3rem;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background: transparent;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 0.58rem 0.8rem;
    margin: 0;
    transition: all 0.16s ease;
    cursor: pointer;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(148, 163, 184, 0.2);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label > div:first-child {
    display: none;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #1D4ED8 0%, #2563EB 100%);
    border-color: rgba(147, 197, 253, 0.45);
    box-shadow: 0 4px 12px rgba(29, 78, 216, 0.35);
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}
section[data-testid="stSidebar"] .sidebar-status-box {
    background: rgba(15, 23, 42, 0.55);
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 12px;
    padding: 0.85rem 0.95rem;
    margin-top: 0.75rem;
    font-size: 0.82rem;
}
section[data-testid="stSidebar"] .sidebar-status-row {
    display: flex;
    justify-content: space-between;
    padding: 0.22rem 0;
    color: #CBD5E1;
}
section[data-testid="stSidebar"] .sidebar-status-row strong {
    color: #FFFFFF;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
}

/* Website Top Bar & Hero Header */
.web-topbar {
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.65rem 1.15rem;
    margin-bottom: 0.9rem;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.web-breadcrumb {
    font-size: 0.84rem;
    color: var(--text-secondary);
    font-weight: 600;
}
.web-breadcrumb span {
    color: var(--blue-700);
    font-weight: 700;
}
.web-status-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    background: #ECFDF5;
    color: #065F46;
    border: 1px solid #A7F3D0;
    border-radius: 999px;
    padding: 0.24rem 0.75rem;
    font-size: 0.76rem;
    font-weight: 700;
}
.web-status-dot {
    width: 7px;
    height: 7px;
    background: #10B981;
    border-radius: 50%;
    display: inline-block;
}
.hero-banner {
    background: radial-gradient(circle at top right, #1E40AF 0%, #0F172A 62%, #0B132B 100%);
    color: #FFFFFF;
    padding: 1.55rem 1.85rem;
    border-radius: 16px;
    margin-bottom: 1.25rem;
    box-shadow: 0 12px 28px rgba(15, 23, 42, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.08);
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 1rem;
    flex-wrap: wrap;
}
.hero-kicker {
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    color: #93C5FD;
    font-weight: 700;
    margin-bottom: 0.3rem;
}
.hero-banner h1 {
    margin: 0;
    font-size: 1.75rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #FFFFFF;
    line-height: 1.2;
}
.hero-banner p {
    margin: 0.4rem 0 0 0;
    color: #CBD5E1;
    font-size: 0.94rem;
    max-width: 760px;
}
.hero-chip {
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    border-radius: 10px;
    padding: 0.55rem 0.9rem;
    font-size: 0.8rem;
    color: #F8FAFC;
    font-weight: 600;
    white-space: nowrap;
}

/* Bento KPI Cards */
.kpi-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1rem 1.15rem;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
    height: 100%;
    position: relative;
    overflow: hidden;
}
.kpi-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #1E3A8A, #3B82F6);
}
.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(15, 23, 42, 0.07);
}
.kpi-label {
    font-size: 0.74rem;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 700;
}
.kpi-value {
    font-family: 'JetBrains Mono', 'Plus Jakarta Sans', monospace;
    font-size: 1.48rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-top: 0.3rem;
    font-variant-numeric: tabular-nums;
}
.kpi-sub {
    font-size: 0.8rem;
    color: var(--text-secondary);
    margin-top: 0.22rem;
}

/* Clean Web Surfaces & Form Polish */
.surface-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.2rem 1.35rem;
    box-shadow: 0 2px 12px rgba(15, 23, 42, 0.04);
    margin-bottom: 1rem;
}
.surface-title {
    font-size: 1rem;
    font-weight: 700;
    color: var(--text-primary);
    margin-bottom: 0.25rem;
}
.surface-desc {
    font-size: 0.86rem;
    color: var(--text-secondary);
    margin-bottom: 0.75rem;
}

div[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.25rem 1.4rem 1.4rem 1.4rem;
    box-shadow: 0 4px 18px rgba(15, 23, 42, 0.04);
}
button[kind="primaryFormSubmit"], .stDownloadButton > button {
    border-radius: 10px !important;
    font-weight: 700 !important;
    padding-top: 0.58rem !important;
    padding-bottom: 0.58rem !important;
    transition: all 0.15s ease !important;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 0.4rem;
    background: #F1F5F9;
    padding: 0.32rem;
    border-radius: 12px;
    margin-bottom: 0.85rem;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 9px;
    padding: 0.48rem 0.9rem;
    font-weight: 600;
    font-size: 0.85rem;
    color: #334155;
}
.stTabs [aria-selected="true"] {
    background: #FFFFFF !important;
    color: #1D4ED8 !important;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.08);
}

/* Result Showcase Cards */
.result-banner-good {
    background: linear-gradient(135deg, #ECFDF5 0%, #D1FAE5 100%);
    border: 1px solid #6EE7B7;
    border-left: 6px solid #059669;
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 1rem;
}
.result-banner-bad {
    background: linear-gradient(135deg, #FEF2F2 0%, #FEE2E2 100%);
    border: 1px solid #FCA5A5;
    border-left: 6px solid #DC2626;
    border-radius: 14px;
    padding: 1.25rem 1.5rem;
    margin-bottom: 1rem;
}
.prob-bar-wrap {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.15rem 1.35rem;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}
.prob-track {
    width: 100%;
    height: 18px;
    border-radius: 999px;
    background: #E2E8F0;
    overflow: hidden;
    display: flex;
    margin: 0.65rem 0;
}
.prob-fill-good {
    background: linear-gradient(90deg, #059669, #10B981);
    height: 100%;
}
.prob-fill-bad {
    background: linear-gradient(90deg, #DC2626, #EF4444);
    height: 100%;
}

.notice-disclaimer {
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #D97706;
    border-radius: 10px;
    padding: 0.75rem 1rem;
    font-size: 0.85rem;
    color: #78350F;
    margin-bottom: 1rem;
}
.preferred-badge {
    background: linear-gradient(135deg, #EFF6FF 0%, #DBEAFE 100%);
    border: 1px solid #93C5FD;
    border-left: 5px solid #1D4ED8;
    border-radius: 12px;
    padding: 0.95rem 1.2rem;
    color: #1E293B;
    margin-bottom: 1rem;
}

/* Pipeline Workflow Nodes */
.workflow-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.75rem;
    margin: 0.9rem 0 1.25rem 0;
}
.workflow-node {
    background: var(--surface);
    border: 1px solid var(--border);
    border-top: 3px solid #1D4ED8;
    border-radius: 12px;
    padding: 0.85rem 1rem;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}
.workflow-step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 700;
    color: #1D4ED8;
    text-transform: uppercase;
}
.workflow-step-title {
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0.18rem 0;
}
.workflow-step-file {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    color: var(--text-secondary);
}

.empty-state-card {
    background: var(--surface);
    border: 1px dashed var(--border-strong);
    border-radius: 16px;
    padding: 2.5rem 1.5rem;
    text-align: center;
    color: var(--text-secondary);
}

@media (max-width: 900px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; }
    .workflow-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 600px) {
    .hero-banner { padding: 1.15rem; }
    .hero-banner h1 { font-size: 1.35rem; }
    .workflow-grid { grid-template-columns: 1fr; }
    .web-topbar { flex-direction: column; align-items: flex-start; gap: 0.4rem; }
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

NAV_PAGES = [
    "💳 Credit Risk Predictor",
    "📊 Analytics Dashboard",
    "🧠 Model Information",
    "🗂️ Dataset Information",
    "🔄 Project Methodology",
    "🕒 Prediction History",
]

SECTION_SHORT_TABS = {
    "1. Account and Credit Standing": "1. Account & Credit",
    "2. Personal and Employment Information": "2. Personal & Job",
    "3. Loan and Financial Details": "3. Loan Details",
    "4. Housing and Existing Financial Commitments": "4. Housing & Assets",
    "5. Other Applicant Information": "5. Other Info",
}


@st.cache_resource
def get_cached_artifacts() -> dict:
    """Load and cache trained models, preprocessor, dataset, and evaluation outputs."""
    return load_artifacts()


def init_session_state() -> None:
    """Initialize session state keys for form defaults and prediction history."""
    if "prediction_history" not in st.session_state:
        st.session_state["prediction_history"] = []
    if "prediction_counter" not in st.session_state:
        st.session_state["prediction_counter"] = 0
    if "last_prediction" not in st.session_state:
        st.session_state["last_prediction"] = None
    for attr, meta in ATTRIBUTE_SCHEMA.items():
        key = f"input_{attr}"
        if key not in st.session_state:
            st.session_state[key] = meta["default"]


def apply_sample_profile(profile_name: str) -> None:
    """Populate session input state from a verified sample profile."""
    profile = SAMPLE_PROFILES[profile_name]
    for attr, value in profile.items():
        st.session_state[f"input_{attr}"] = value


def render_page_header(page_title: str, subtitle: str, badge_text: str = "UCI German Credit (ID 144)") -> None:
    """Render a consistent website-grade top bar and hero banner across all pages."""
    st.markdown(
        f"""
<div class="web-topbar">
<div class="web-breadcrumb">{PROJECT_TITLE} &nbsp;/&nbsp; <span>{page_title}</span></div>
<div class="web-status-pill"><span class="web-status-dot"></span>Pipeline Ready • 61 Features</div>
</div>
<div class="hero-banner">
<div>
<div class="hero-kicker">{PROJECT_TITLE} — {PROJECT_SUBTITLE}</div>
<h1>{page_title}</h1>
<p>{subtitle}</p>
</div>
<div class="hero-chip">{badge_text}</div>
</div>
""",
        unsafe_allow_html=True,
    )


def render_kpi_card(label: str, value: str, sub: str = "") -> None:
    """Render a clean styled KPI card."""
    sub_html = f'<div class="kpi-sub">{sub}</div>' if sub else ""
    st.markdown(
        f"""
<div class="kpi-card">
<div class="kpi-label">{label}</div>
<div class="kpi-value">{value}</div>
{sub_html}
</div>
""",
        unsafe_allow_html=True,
    )


def render_svg_gauge_and_split(good_prob: float, bad_prob: float, model_name: str, risk_tier: str) -> None:
    """Render a custom SVG radial credit-health gauge paired with a crisp probability split bar."""
    angle_deg = 180.0 * (good_prob / 100.0)
    rad = math.radians(180.0 - angle_deg)
    needle_x = 110 + 74 * math.cos(rad)
    needle_y = 110 - 74 * math.sin(rad)
    accent = "#059669" if good_prob >= 50.0 else "#DC2626"

    g_col, b_col = st.columns([1, 1.55])
    with g_col:
        st.markdown(
            f"""
<div class="prob-bar-wrap" style="text-align:center;">
<div class="kpi-label">Creditworthiness Score Gauge</div>
<svg viewBox="0 0 220 132" width="100%" style="max-width:250px; margin:0.35rem auto 0 auto; display:block;">
<path d="M 28 110 A 82 82 0 0 1 192 110" fill="none" stroke="#E2E8F0" stroke-width="16" stroke-linecap="round"/>
<path d="M 28 110 A 82 82 0 0 1 192 110" fill="none" stroke="{accent}" stroke-width="16" stroke-linecap="round"
stroke-dasharray="{257.6 * (good_prob / 100.0):.1f} 257.6"/>
<line x1="110" y1="110" x2="{needle_x:.1f}" y2="{needle_y:.1f}" stroke="#0F172A" stroke-width="3.2" stroke-linecap="round"/>
<circle cx="110" cy="110" r="6" fill="#0F172A"/>
<text x="110" y="92" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="22" font-weight="700" fill="#0F172A">{good_prob:.1f}%</text>
<text x="110" y="127" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-size="11" font-weight="600" fill="#475569">Good Credit Confidence</text>
</svg>
</div>
""",
            unsafe_allow_html=True,
        )

    with b_col:
        st.markdown(
            f"""
<div class="prob-bar-wrap" style="height:100%;">
<div class="kpi-label">Class Probability Breakdown ({model_name})</div>
<div style="display:flex; justify-content:space-between; margin-top:0.65rem; font-weight:700; font-size:0.95rem;">
<span style="color:#047857;">Good Credit (Class 0): {good_prob:.2f}%</span>
<span style="color:#B91C1C;">Bad Credit (Class 1): {bad_prob:.2f}%</span>
</div>
<div class="prob-track">
<div class="prob-fill-good" style="width:{good_prob:.2f}%;"></div>
<div class="prob-fill-bad" style="width:{bad_prob:.2f}%;"></div>
</div>
<div style="display:flex; justify-content:space-between; font-size:0.82rem; color:#475569; margin-top:0.35rem;">
<span>Risk Band: <strong style="color:#0F172A;">{risk_tier}</strong></span>
<span>Decision Threshold: <strong style="color:#0F172A;">50.0%</strong></span>
</div>
<p style="font-size:0.82rem; color:#475569; margin:0.75rem 0 0 0;">
Note: Probabilities reflect uncalibrated statistical scores derived from the 61-feature preprocessing pipeline.
</p>
</div>
""",
            unsafe_allow_html=True,
        )


def _render_section_inputs(section: str, user_input: dict) -> None:
    """Render two-column inputs for a single logical applicant section."""
    section_attrs = [
        attr for attr in FEATURE_ORDER if ATTRIBUTE_SCHEMA[attr]["section"] == section
    ]
    col_left, col_right = st.columns(2)
    for idx, attr in enumerate(section_attrs):
        meta = ATTRIBUTE_SCHEMA[attr]
        target_col = col_left if idx % 2 == 0 else col_right
        state_key = f"input_{attr}"

        with target_col:
            if meta["type"] == "numeric":
                user_input[attr] = st.number_input(
                    f"{meta['label']} *",
                    min_value=int(meta["min"]),
                    max_value=int(meta["max"]),
                    step=int(meta["step"]),
                    key=state_key,
                    help=meta["tooltip"],
                )
            else:
                codes = list(meta["options"].keys())
                user_input[attr] = st.selectbox(
                    f"{meta['label']} *",
                    options=codes,
                    format_func=lambda c, opts=meta["options"]: f"{opts[c]} ({c})",
                    key=state_key,
                    help=meta["tooltip"],
                )


def render_predictor_page(artifacts: dict) -> None:
    """Render the interactive Credit Risk Prediction workspace (Phases 5, 6, 7)."""
    render_page_header(
        "Credit Risk Predictor",
        "Evaluate applicant credit profiles through verified UCI German Credit mappings and the exact training preprocessor.",
        badge_text="Live Scoring Console",
    )

    st.markdown(
        """
<div class="notice-disclaimer">
<strong>Educational Estimate Notice:</strong> Predictions reflect historical statistical patterns from the UCI German Credit dataset and must not be used as a real or guaranteed lending decision.
</div>
""",
        unsafe_allow_html=True,
    )

    with st.container():
        ctrl1, ctrl2, ctrl3, ctrl4 = st.columns([1.45, 1.65, 0.85, 1.15])
        with ctrl1:
            selected_model = st.selectbox(
                "Prediction Model *",
                options=["Logistic Regression", "Random Forest"],
                index=0,
                help="Logistic Regression is the preferred baseline (78.00% accuracy, 80.40% ROC-AUC).",
            )
        with ctrl2:
            selected_profile = st.selectbox(
                "Quick-Fill Sample Applicant",
                options=list(SAMPLE_PROFILES.keys()),
                index=0,
                help="Load a verified applicant preset for instant testing or demonstration.",
            )
        with ctrl3:
            st.write("")
            st.write("")
            if st.button("Load Sample", width="stretch"):
                apply_sample_profile(selected_profile)
                st.toast(f"Loaded: {selected_profile}")
        with ctrl4:
            st.write("")
            st.write("")
            expand_all = st.toggle(
                "Expand all sections",
                value=False,
                help="Switch between compact tabbed sections and a full single-page form.",
            )

    st.caption("All 20 fields marked with `*` are required and validated prior to scoring.")

    with st.form("credit_prediction_form"):
        user_input = {}
        if expand_all:
            for section in SECTIONS:
                st.markdown(f"#### {section}")
                _render_section_inputs(section, user_input)
                st.divider()
        else:
            tabs = st.tabs([SECTION_SHORT_TABS[s] for s in SECTIONS])
            for tab, section in zip(tabs, SECTIONS):
                with tab:
                    st.markdown(f"**{section}**")
                    _render_section_inputs(section, user_input)

        submitted = st.form_submit_button(
            "Run Credit Risk Assessment",
            type="primary",
            width="stretch",
        )

    if submitted:
        try:
            with st.spinner("Transforming 20 applicant attributes into 61 model features..."):
                next_id = st.session_state["prediction_counter"] + 1
                result = predict_credit_risk(
                    user_input=user_input,
                    model_name=selected_model,
                    preprocessor=artifacts["preprocessor"],
                    models=artifacts["models"],
                    prediction_id=next_id,
                )
            st.session_state["prediction_counter"] = next_id
            st.session_state["last_prediction"] = result
            st.session_state["prediction_history"].insert(0, result)
        except ValueError as val_err:
            st.error(f"Input Validation Error: {val_err}")
        except Exception as exc:
            st.error(f"Prediction failed safely: {exc}")

    result = st.session_state.get("last_prediction")
    if result:
        st.markdown(f"### Assessment Result — Prediction #{result['prediction_id']}")
        if result["prediction_code"] == 0:
            st.markdown(
                f"""
<div class="result-banner-good">
<div style="font-size:0.78rem; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:#047857;">Assessment Verdict</div>
<h2 style="margin:0.15rem 0 0 0; color:#065F46; font-size:1.5rem;">GOOD CREDIT — {result['risk_tier']}</h2>
<p style="margin:0.35rem 0 0 0; color:#064E3B; font-size:0.92rem;">
Scored with <strong>{result['model_name']}</strong> • Estimated Good Credit probability: <strong>{result['good_credit_prob']:.2f}%</strong>
</p>
</div>
""",
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
<div class="result-banner-bad">
<div style="font-size:0.78rem; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:#B91C1C;">Assessment Verdict</div>
<h2 style="margin:0.15rem 0 0 0; color:#991B1B; font-size:1.5rem;">BAD CREDIT — {result['risk_tier']}</h2>
<p style="margin:0.35rem 0 0 0; color:#7F1D1D; font-size:0.92rem;">
Scored with <strong>{result['model_name']}</strong> • Estimated Bad Credit probability: <strong>{result['bad_credit_prob']:.2f}%</strong>
</p>
</div>
""",
                unsafe_allow_html=True,
            )

        m1, m2, m3, m4 = st.columns(4)
        with m1:
            render_kpi_card("Predicted Class", result["prediction_label"], f"Model: {result['model_name']}")
        with m2:
            render_kpi_card("Good Credit Prob.", f"{result['good_credit_prob']:.2f}%", "Class 0 likelihood")
        with m3:
            render_kpi_card("Bad Credit Prob.", f"{result['bad_credit_prob']:.2f}%", "Class 1 default risk")
        with m4:
            render_kpi_card("Risk Indicator", result["risk_tier"].replace(" Estimated Risk", ""), result["timestamp"])

        st.write("")
        render_svg_gauge_and_split(
            result["good_credit_prob"],
            result["bad_credit_prob"],
            result["model_name"],
            result["risk_tier"],
        )

        st.write("")
        dl_col1, dl_col2 = st.columns(2)
        with dl_col1:
            try:
                pdf_bytes = generate_prediction_pdf(result)
                st.download_button(
                    label="Download PDF Prediction Report",
                    data=pdf_bytes,
                    file_name=f"credit_report_{result['prediction_id']}.pdf",
                    mime="application/pdf",
                    width="stretch",
                )
            except Exception as exc:
                st.error(f"PDF export unavailable: {exc}")
        with dl_col2:
            try:
                csv_bytes = generate_prediction_csv([result])
                st.download_button(
                    label="Download CSV Prediction Report",
                    data=csv_bytes,
                    file_name=f"credit_report_{result['prediction_id']}.csv",
                    mime="text/csv",
                    width="stretch",
                )
            except Exception as exc:
                st.error(f"CSV export unavailable: {exc}")

        exp_col1, exp_col2 = st.columns([1, 1.25])
        with exp_col1:
            st.markdown("#### Key Influencing Drivers")
            if result["drivers"]:
                st.dataframe(pd.DataFrame(result["drivers"]), width="stretch", hide_index=True)
            else:
                st.write("No driver breakdown available for this model.")
        with exp_col2:
            st.markdown("#### Applicant Input Summary")
            summary_df = pd.DataFrame(result["input_summary"])[["Field", "Input Value", "Attribute"]]
            st.dataframe(summary_df, width="stretch", hide_index=True, height=280)


def _render_interactive_confusion_matrix(cm: list, title: str) -> None:
    """Render an interactive Altair confusion matrix with Actual Class and Predicted Class axes."""
    labels = ["Good Credit (0)", "Bad Credit (1)"]
    rows = []
    total = sum(sum(r) for r in cm)
    for actual_idx, actual_label in enumerate(labels):
        for pred_idx, pred_label in enumerate(labels):
            count = int(cm[actual_idx][pred_idx])
            pct = (count / total * 100) if total else 0.0
            rows.append(
                {
                    "Actual Class": actual_label,
                    "Predicted Class": pred_label,
                    "Count": count,
                    "Text": f"{count} ({pct:.1f}%)",
                }
            )
    cm_df = pd.DataFrame(rows)
    base = alt.Chart(cm_df).encode(
        x=alt.X("Predicted Class:N", sort=labels, title="Predicted Class"),
        y=alt.Y("Actual Class:N", sort=labels, title="Actual Class"),
    )
    heatmap = base.mark_rect(cornerRadius=6).encode(
        color=alt.Color("Count:Q", scale=alt.Scale(scheme="blues"), legend=None),
        tooltip=[
            alt.Tooltip("Actual Class:N"),
            alt.Tooltip("Predicted Class:N"),
            alt.Tooltip("Count:Q"),
        ],
    )
    text = base.mark_text(fontSize=14, fontWeight="bold").encode(
        text="Text:N",
        color=alt.condition(alt.datum.Count > 70, alt.value("white"), alt.value("#0F172A")),
    )
    st.altair_chart(
        (heatmap + text).properties(height=270, title=title),
        width="stretch",
    )


def render_dashboard_page(artifacts: dict) -> None:
    """Render the Financial Analytics & Model Evaluation Dashboard (Phase 4)."""
    render_page_header(
        "Analytics Dashboard",
        "Interactive evaluation of baseline test metrics, confusion matrices, ROC curves, class distribution, and overfitting diagnostics.",
        badge_text="Test Baseline: n = 200",
    )

    eval_summary = artifacts["eval_summary"]
    comparison_df = artifacts["comparison_df"]
    train_vs_test_df = artifacts["train_vs_test_df"]
    raw_df = artifacts["raw_df"]
    dataset_info = eval_summary.get("dataset", {})

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    with k1:
        render_kpi_card("Total Records", f"{dataset_info.get('total_records', len(raw_df)):,}", "UCI Dataset 144")
    with k2:
        render_kpi_card("Training Split", f"{dataset_info.get('train_records', 800):,}", "80% Stratified")
    with k3:
        render_kpi_card("Testing Split", f"{dataset_info.get('test_records', 200):,}", "20% Held-out")
    with k4:
        render_kpi_card("Trained Models", "2", "LR & Random Forest")
    with k5:
        render_kpi_card("Preferred Model", "Logistic Reg.", "Baseline winner")
    with k6:
        render_kpi_card("Preferred Accuracy", "78.00%", "ROC-AUC: 80.40%")

    st.write("")
    if not comparison_df.empty:
        st.markdown(
            """
<div class="preferred-badge">
<strong>Preferred Baseline — Logistic Regression:</strong> Selected based on superior overall test performance
(<strong>78.00% Accuracy</strong>, <strong>53.33% Recall</strong>, <strong>59.26% F1-Score</strong>,
<strong>80.40% ROC-AUC</strong>). Random Forest achieves slightly higher Precision (<strong>67.65%</strong> vs.
<strong>66.67%</strong>) but suffers from substantially lower Recall (<strong>38.33%</strong> vs.
<strong>53.33%</strong>) and F1-Score (<strong>48.94%</strong> vs. <strong>59.26%</strong>).
</div>
""",
            unsafe_allow_html=True,
        )

        st.subheader("Baseline Model Performance")
        for _, row in comparison_df.iterrows():
            tag = " • Preferred Baseline" if row["Model"] == "Logistic Regression" else ""
            st.markdown(f"**{row['Model']}{tag}**")
            c1, c2, c3, c4, c5 = st.columns(5)
            with c1:
                render_kpi_card("Accuracy", f"{row['Accuracy'] * 100:.2f}%")
            with c2:
                render_kpi_card("Precision", f"{row['Precision'] * 100:.2f}%")
            with c3:
                render_kpi_card("Recall", f"{row['Recall'] * 100:.2f}%")
            with c4:
                render_kpi_card("F1-Score", f"{row['F1-Score'] * 100:.2f}%")
            with c5:
                render_kpi_card("ROC-AUC", f"{row['ROC-AUC'] * 100:.2f}%")
            st.write("")

        st.subheader("Interactive Model Comparison")
        chart_col, table_col = st.columns([1.4, 1])
        with chart_col:
            melted = comparison_df.melt(
                id_vars="Model",
                value_vars=["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"],
                var_name="Metric",
                value_name="Score",
            )
            melted["Percent"] = (melted["Score"] * 100).round(2)
            bar_chart = (
                alt.Chart(melted)
                .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
                .encode(
                    x=alt.X("Metric:N", sort=["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"], title="Evaluation Metric"),
                    y=alt.Y("Percent:Q", scale=alt.Scale(domain=[0, 100]), title="Score (%)"),
                    color=alt.Color(
                        "Model:N",
                        scale=alt.Scale(domain=["Logistic Regression", "Random Forest"], range=["#1D4ED8", "#D97706"]),
                    ),
                    xOffset="Model:N",
                    tooltip=[
                        alt.Tooltip("Model:N"),
                        alt.Tooltip("Metric:N"),
                        alt.Tooltip("Percent:Q", title="Score (%)", format=".2f"),
                    ],
                )
                .properties(height=340, title="Model Comparison Across Evaluation Metrics (Test Set)")
            )
            st.altair_chart(bar_chart, width="stretch")

        with table_col:
            formatted = comparison_df.copy()
            for col in ["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]:
                formatted[col] = (formatted[col] * 100).map(lambda v: f"{v:.2f}%")
            st.markdown("**Baseline Comparison Table (`model_comparison.csv`)**")
            st.dataframe(formatted, width="stretch", hide_index=True)

            st.markdown(
                """
<div class="surface-card" style="margin-top:0.75rem;">
<div class="surface-title">Key Takeaway</div>
<div class="surface-desc" style="margin-bottom:0;">
Logistic Regression detects <strong>32 / 60</strong> Bad Credit cases (53.33% Recall) compared to
<strong>23 / 60</strong> for Random Forest (38.33% Recall), making it significantly stronger at catching default risk.
</div>
</div>
""",
                unsafe_allow_html=True,
            )

    st.subheader("Confusion Matrices (Test Set, n = 200)")
    cm_dict = eval_summary.get("confusion_matrices", {})
    cm1, cm2 = st.columns(2)
    with cm1:
        if "Logistic Regression" in cm_dict:
            _render_interactive_confusion_matrix(
                cm_dict["Logistic Regression"],
                "Logistic Regression — Confusion Matrix",
            )
        else:
            p = OUTPUTS_ROOT / "logistic_regression_confusion_matrix.png"
            if p.exists():
                st.image(str(p), caption="Logistic Regression Confusion Matrix", width="stretch")
    with cm2:
        if "Random Forest" in cm_dict:
            _render_interactive_confusion_matrix(
                cm_dict["Random Forest"],
                "Random Forest — Confusion Matrix",
            )
        else:
            p = OUTPUTS_ROOT / "random_forest_confusion_matrix.png"
            if p.exists():
                st.image(str(p), caption="Random Forest Confusion Matrix", width="stretch")

    st.subheader("ROC Curves & Dataset Class Distribution")
    roc_col, dist_col = st.columns(2)
    with roc_col:
        roc_dict = eval_summary.get("roc_curves", {})
        if roc_dict:
            roc_rows = []
            for m_name, info in roc_dict.items():
                label = f"{m_name} (AUC = {info['auc']:.4f})"
                for fpr_v, tpr_v in zip(info["fpr"], info["tpr"]):
                    roc_rows.append({"FPR": float(fpr_v), "TPR": float(tpr_v), "Curve": label})
            roc_df = pd.DataFrame(roc_rows)
            diag_df = pd.DataFrame({"FPR": [0.0, 1.0], "TPR": [0.0, 1.0]})

            roc_line = (
                alt.Chart(roc_df)
                .mark_line(strokeWidth=2.6)
                .encode(
                    x=alt.X("FPR:Q", title="False Positive Rate (1 - Specificity)", scale=alt.Scale(domain=[0, 1])),
                    y=alt.Y("TPR:Q", title="True Positive Rate (Sensitivity)", scale=alt.Scale(domain=[0, 1])),
                    color=alt.Color("Curve:N", title="Model ROC-AUC", scale=alt.Scale(range=["#1D4ED8", "#D97706"])),
                    tooltip=[
                        alt.Tooltip("Curve:N", title="Model"),
                        alt.Tooltip("FPR:Q", format=".3f"),
                        alt.Tooltip("TPR:Q", format=".3f"),
                    ],
                )
            )
            diag_line = (
                alt.Chart(diag_df)
                .mark_line(strokeDash=[5, 5], color="#64748B")
                .encode(x="FPR:Q", y="TPR:Q")
            )
            st.altair_chart(
                (roc_line + diag_line).properties(height=350, title="ROC Curves Comparison (Test Set)"),
                width="stretch",
            )

    with dist_col:
        class_counts = raw_df["class"].value_counts().sort_index()
        good_n = int(class_counts.get(1, 0))
        bad_n = int(class_counts.get(2, 0))
        total_n = good_n + bad_n

        d1, d2 = st.columns(2)
        with d1:
            render_kpi_card("Good Credit (Class 1 -> 0)", f"{good_n:,}", f"{(good_n / total_n * 100):.1f}% of dataset")
        with d2:
            render_kpi_card("Bad Credit (Class 2 -> 1)", f"{bad_n:,}", f"{(bad_n / total_n * 100):.1f}% of dataset")

        dist_rows = pd.DataFrame(
            [
                {"Split": "Full (1,000)", "Class": "Good Credit (0)", "Count": good_n},
                {"Split": "Full (1,000)", "Class": "Bad Credit (1)", "Count": bad_n},
                {"Split": "Train (800)", "Class": "Good Credit (0)", "Count": 560},
                {"Split": "Train (800)", "Class": "Bad Credit (1)", "Count": 240},
                {"Split": "Test (200)", "Class": "Good Credit (0)", "Count": 140},
                {"Split": "Test (200)", "Class": "Bad Credit (1)", "Count": 60},
            ]
        )
        dist_chart = (
            alt.Chart(dist_rows)
            .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
            .encode(
                x=alt.X("Split:N", sort=["Full (1,000)", "Train (800)", "Test (200)"], title="Dataset Split"),
                y=alt.Y("Count:Q", title="Record Count"),
                color=alt.Color(
                    "Class:N",
                    scale=alt.Scale(domain=["Good Credit (0)", "Bad Credit (1)"], range=["#059669", "#DC2626"]),
                ),
                xOffset="Class:N",
                tooltip=[alt.Tooltip("Split:N"), alt.Tooltip("Class:N"), alt.Tooltip("Count:Q")],
            )
            .properties(height=250, title="Stratified Class Distribution (70% Good / 30% Bad)")
        )
        st.altair_chart(dist_chart, width="stretch")

    if not train_vs_test_df.empty:
        st.subheader("Training vs Testing Generalization (Overfitting Diagnostics)")
        tvt1, tvt2 = st.columns([1.15, 1])
        with tvt1:
            disp_tvt = train_vs_test_df.copy()
            for col in ["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]:
                disp_tvt[col] = (disp_tvt[col] * 100).map(lambda v: f"{v:.2f}%")
            st.dataframe(disp_tvt, width="stretch", hide_index=True)
            st.warning(
                "Overfitting Finding: Random Forest (`max_depth=None`) achieves 100.00% on training data "
                "but drops 24.00% on test accuracy (76.00%). Logistic Regression shows minimal generalization gap (0.37%)."
            )
        with tvt2:
            tvt_melt = train_vs_test_df.melt(
                id_vars=["Model", "Split"],
                value_vars=["Accuracy", "ROC-AUC"],
                var_name="Metric",
                value_name="Score",
            )
            tvt_melt["Percent"] = (tvt_melt["Score"] * 100).round(2)
            tvt_melt["Series"] = tvt_melt["Model"] + " (" + tvt_melt["Split"] + ")"
            tvt_chart = (
                alt.Chart(tvt_melt)
                .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
                .encode(
                    x=alt.X("Metric:N", title="Metric"),
                    y=alt.Y("Percent:Q", scale=alt.Scale(domain=[0, 105]), title="Score (%)"),
                    color=alt.Color("Series:N", title="Model & Split"),
                    xOffset="Series:N",
                    tooltip=[
                        alt.Tooltip("Series:N"),
                        alt.Tooltip("Metric:N"),
                        alt.Tooltip("Percent:Q", title="Score (%)", format=".2f"),
                    ],
                )
                .properties(height=300, title="Train vs Test Accuracy & ROC-AUC")
            )
            st.altair_chart(tvt_chart, width="stretch")

    with st.expander("View Exported Static Report Figures (`outputs/*.png`)"):
        fig_cols = st.columns(3)
        for idx, (fname, cap) in enumerate(
            [
                ("logistic_regression_confusion_matrix.png", "LR Confusion Matrix"),
                ("random_forest_confusion_matrix.png", "RF Confusion Matrix"),
                ("roc_curves_comparison.png", "Combined ROC Curves"),
            ]
        ):
            fpath = OUTPUTS_ROOT / fname
            if fpath.exists():
                with fig_cols[idx]:
                    st.image(str(fpath), caption=cap, width="stretch")


def render_model_info_page(artifacts: dict) -> None:
    """Render the Model Information page (Phase 6D)."""
    render_page_header(
        "Model Information",
        "Algorithms, hyperparameters, dataset splits, baseline rationale, and model limitations.",
        badge_text="2 Saved Classifiers",
    )

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi_card("Training Size", "800", "Stratified 80% split")
    with k2:
        render_kpi_card("Testing Size", "200", "Stratified 20% split")
    with k3:
        render_kpi_card("Processed Features", "61", "7 numeric + 54 one-hot")
    with k4:
        render_kpi_card("Preferred Baseline", "Logistic Reg.", "78.00% Acc / 80.40% AUC")

    st.write("")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            """
<div class="surface-card">
<div class="surface-title">Logistic Regression (Preferred Baseline)</div>
<div class="surface-desc">Linear log-odds classifier with L2 regularization (`models/logistic_model.pkl`).</div>
<ul style="margin:0; padding-left:1.2rem; color:#334155; font-size:0.9rem;">
<li><strong>Parameters:</strong> <code>max_iter=2000</code>, <code>C=1.0</code>, <code>random_state=42</code></li>
<li><strong>Test Metrics:</strong> Accuracy <strong>78.00%</strong>, Precision <strong>66.67%</strong>, Recall <strong>53.33%</strong>, F1 <strong>59.26%</strong>, ROC-AUC <strong>80.40%</strong></li>
<li><strong>Generalization:</strong> Train accuracy 78.38% vs. Test 78.00% (0.37% gap)</li>
<li><strong>Rationale:</strong> Best ROC-AUC, highest Bad Credit recall, and transparent feature weights.</li>
</ul>
</div>
""",
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            """
<div class="surface-card">
<div class="surface-title">Random Forest Classifier</div>
<div class="surface-desc">200-tree bootstrap ensemble (`models/random_forest_model.pkl`).</div>
<ul style="margin:0; padding-left:1.2rem; color:#334155; font-size:0.9rem;">
<li><strong>Parameters:</strong> <code>n_estimators=200</code>, <code>max_depth=None</code>, <code>class_weight="balanced"</code>, <code>random_state=42</code></li>
<li><strong>Test Metrics:</strong> Accuracy <strong>76.00%</strong>, Precision <strong>67.65%</strong>, Recall <strong>38.33%</strong>, F1 <strong>48.94%</strong>, ROC-AUC <strong>79.49%</strong></li>
<li><strong>Generalization:</strong> Train accuracy 100.00% vs. Test 76.00% (24.00% gap)</li>
<li><strong>Limitation:</strong> Unconstrained tree depth memorizes training samples on 800 rows.</li>
</ul>
</div>
""",
            unsafe_allow_html=True,
        )

    cv_df = artifacts["cv_df"]
    if not cv_df.empty:
        st.subheader("Independent 5-Fold Stratified Cross-Validation (Training Set Only, n = 800)")
        st.dataframe(cv_df, width="stretch", hide_index=True)

    st.subheader("Model Limitations")
    st.markdown(
        """
- **Sample Size (`1,000` records):** Small dataset introduces cross-fold variance (`±5.34%` ROC-AUC std).
- **Historical Currency & Vintage (`1994`):** Credit amounts are in Deutsche Marks (`DM`) and reflect historical credit conditions.
- **Threshold & Calibration:** Default `0.50` threshold limits minority-class Recall under `70/30` imbalance; probabilities are uncalibrated.
- **Demographic Features:** `Attribute9` (personal status/sex) and `Attribute20` (foreign worker) require fairness auditing prior to production deployment.
"""
    )


def render_dataset_info_page(artifacts: dict) -> None:
    """Render the Dataset Information page (Phase 6E)."""
    render_page_header(
        "Dataset Information",
        "UCI Statlog (German Credit Data, ID 144) — source metadata, class distribution, and 20-attribute schema.",
        badge_text="1,000 Records • 20 Attributes",
    )

    raw_df = artifacts["raw_df"]
    class_counts = raw_df["class"].value_counts().sort_index()
    good_n = int(class_counts.get(1, 0))
    bad_n = int(class_counts.get(2, 0))

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("Dataset Source", "UCI ID 144", "Statlog German Credit")
    with c2:
        render_kpi_card("Total Records", f"{raw_df.shape[0]:,}", f"{int(raw_df.duplicated().sum())} duplicates, {int(raw_df.isnull().sum().sum())} missing")
    with c3:
        render_kpi_card("Feature Expansion", "20 -> 61", "7 numeric, 13 categorical")
    with c4:
        render_kpi_card("Class Balance", f"{good_n} / {bad_n}", "70.0% Good / 30.0% Bad")

    st.write("")
    st.markdown(
        """
<div class="surface-card">
<div class="surface-title">Preprocessing & Target Mapping Summary</div>
<ul style="margin:0.4rem 0 0 0; padding-left:1.2rem; color:#334155; font-size:0.9rem;">
<li><strong>Target Encoding:</strong> UCI <code>class = 1</code> (Good Credit) → <code>0</code>; <code>class = 2</code> (Bad Credit) → <code>1</code>.</li>
<li><strong>Train/Test Split:</strong> Stratified 80/20 split (800 train / 200 test, <code>random_state=42</code>) before fitting transformers.</li>
<li><strong>Numeric Pipeline (7 cols):</strong> <code>SimpleImputer(strategy="median")</code> + <code>StandardScaler()</code>.</li>
<li><strong>Categorical Pipeline (13 cols):</strong> <code>SimpleImputer(strategy="most_frequent")</code> + <code>OneHotEncoder(handle_unknown="ignore")</code>.</li>
</ul>
</div>
""",
        unsafe_allow_html=True,
    )

    st.subheader("Verified 20-Attribute Schema")
    schema_rows = [
        {
            "Attribute": attr,
            "Form Section": meta["section"],
            "Field Name": meta["label"],
            "Type": meta["type"].title(),
            "Description": meta["tooltip"],
        }
        for attr, meta in ATTRIBUTE_SCHEMA.items()
    ]
    st.dataframe(pd.DataFrame(schema_rows), width="stretch", hide_index=True)

    st.subheader("Raw Dataset Sample (First 10 Rows)")
    st.dataframe(raw_df.head(10), width="stretch")


def render_methodology_page() -> None:
    """Render the Project Methodology page with connected workflow cards (Phase 6F)."""
    render_page_header(
        "Project Methodology",
        "End-to-end Machine Learning architecture from raw UCI ingestion to real-time validated prediction.",
        badge_text="8-Stage ML Pipeline",
    )

    st.subheader("System Workflow Architecture")
    workflow_nodes = [
        ("Step 01", "Dataset", "load_data.py", "Fetches UCI Statlog German Credit (ID 144) and writes data/raw/credit_data.csv."),
        ("Step 02", "Data Inspection", "inspect_data.py", "Audits dimensions (1,000 × 21), types, missing values (0), and class balance."),
        ("Step 03", "Data Cleaning", "preprocess_data.py", "Removes duplicates and maps UCI class (1 → 0 Good, 2 → 1 Bad)."),
        ("Step 04", "Train/Test Split", "preprocess_data.py", "Applies stratified 80/20 split (800 / 200) prior to fitting transformers."),
        ("Step 05", "Preprocessing", "models/preprocessor.pkl", "Fits median/mode imputation, StandardScaler, and OneHotEncoder (61 features)."),
        ("Step 06", "Model Training", "train_model.py", "Fits Logistic Regression and Random Forest exclusively on the 800-row training split."),
        ("Step 07", "Model Evaluation", "evaluate_model.py", "Generates Train/Test metrics, confusion matrices, ROC curves, and 5-fold CV."),
        ("Step 08", "Credit Prediction", "app.py + credit_utils.py", "Validates inputs, transforms via preprocessor.pkl, logs history, exports PDF/CSV."),
    ]

    cards_html = "".join(
        f"""
<div class="workflow-node">
<div class="workflow-step-num">{step}</div>
<div class="workflow-step-title">{title}</div>
<div class="workflow-step-file">{fname}</div>
<p style="font-size:0.8rem; color:#475569; margin:0.35rem 0 0 0;">{desc}</p>
</div>
"""
        for step, title, fname, desc in workflow_nodes
    )
    st.markdown(f'<div class="workflow-grid">{cards_html}</div>', unsafe_allow_html=True)


def render_history_page() -> None:
    """Render session-state prediction history and CSV export (Phase 6A-B)."""
    render_page_header(
        "Prediction History",
        "In-memory session audit log (never persisted to disk or external databases).",
        badge_text="Session State Only",
    )

    history = st.session_state.get("prediction_history", [])
    if not history:
        st.markdown(
            """
<div class="empty-state-card">
<h3 style="margin:0; color:#0F172A;">No Predictions Logged Yet</h3>
<p style="margin:0.45rem 0 0 0; font-size:0.92rem;">
Run an assessment from the <strong>Credit Risk Predictor</strong> page to populate this session log and enable CSV batch export.
</p>
</div>
""",
            unsafe_allow_html=True,
        )
        return

    good_count = sum(1 for item in history if item["prediction_code"] == 0)
    bad_count = len(history) - good_count
    avg_bad_prob = sum(item["bad_credit_prob"] for item in history) / len(history)

    h1, h2, h3, h4 = st.columns(4)
    with h1:
        render_kpi_card("Total Predictions", str(len(history)))
    with h2:
        render_kpi_card("Good Credit", str(good_count))
    with h3:
        render_kpi_card("Bad Credit", str(bad_count))
    with h4:
        render_kpi_card("Avg. Bad Risk Prob.", f"{avg_bad_prob:.2f}%")

    st.write("")
    history_rows = [
        {
            "Prediction ID": item.get("prediction_id", idx),
            "Timestamp": item["timestamp"],
            "Selected Model": item["model_name"],
            "Prediction Result": item["prediction_label"],
            "Good Credit Prob (%)": item["good_credit_prob"],
            "Bad Credit Prob (%)": item["bad_credit_prob"],
        }
        for idx, item in enumerate(history, start=1)
    ]
    st.dataframe(pd.DataFrame(history_rows), width="stretch", hide_index=True)

    b1, b2 = st.columns(2)
    with b1:
        st.download_button(
            label="Download Prediction History (CSV)",
            data=generate_prediction_csv(history),
            file_name="credit_prediction_history.csv",
            mime="text/csv",
            width="stretch",
        )
    with b2:
        if st.button("Clear Session History", width="stretch"):
            st.session_state["prediction_history"] = []
            st.rerun()


def main() -> None:
    """Entry point for the Credit Scoring Streamlit application."""
    init_session_state()

    try:
        artifacts = get_cached_artifacts()
    except Exception as exc:
        st.error(f"Failed to load required model or dataset artifacts: {exc}")
        st.stop()

    with st.sidebar:
        st.markdown(
            f"""
<div class="sidebar-brand">
<div class="brand-title">💳 {PROJECT_TITLE}</div>
<div class="brand-sub">{PROJECT_SUBTITLE}</div>
</div>
""",
            unsafe_allow_html=True,
        )
        selected_page = st.radio(
            "Workspace Navigation",
            options=NAV_PAGES,
            index=0,
            label_visibility="collapsed",
        )
        st.markdown(
            f"""
<div class="sidebar-status-box">
<div style="font-weight:700; color:#FFFFFF; margin-bottom:0.35rem; font-size:0.8rem; text-transform:uppercase; letter-spacing:0.05em;">Active Baseline</div>
<div class="sidebar-status-row"><span>Preferred</span><strong>Logistic Reg.</strong></div>
<div class="sidebar-status-row"><span>Test Acc.</span><strong>78.00%</strong></div>
<div class="sidebar-status-row"><span>ROC-AUC</span><strong>80.40%</strong></div>
<div class="sidebar-status-row"><span>Session Runs</span><strong>{len(st.session_state['prediction_history'])}</strong></div>
</div>
<p style="font-size:0.74rem; color:#94A3B8; margin-top:0.65rem; line-height:1.4;">
Privacy: Applicant inputs and session history remain strictly in memory and are never saved to disk.
</p>
""",
            unsafe_allow_html=True,
        )

    if selected_page == "💳 Credit Risk Predictor":
        render_predictor_page(artifacts)
    elif selected_page == "📊 Analytics Dashboard":
        render_dashboard_page(artifacts)
    elif selected_page == "🧠 Model Information":
        render_model_info_page(artifacts)
    elif selected_page == "🗂️ Dataset Information":
        render_dataset_info_page(artifacts)
    elif selected_page == "🔄 Project Methodology":
        render_methodology_page()
    elif selected_page == "🕒 Prediction History":
        render_history_page()


if __name__ == "__main__":
    main()
