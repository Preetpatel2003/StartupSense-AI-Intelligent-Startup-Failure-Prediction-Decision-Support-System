"""
app.py - StartupSense AI  ·  Main Entry Point
=========================================================
Intelligent Decision-Support System for Startup Failure
Prediction and Risk Evaluation (India Startup Dataset)

Run:   streamlit run app.py
"""

import streamlit as st
from streamlit_option_menu import option_menu

# ── local modules ──────────────────────────────────────
import auth
from pages.owner_pages import (
    render_home,
    render_dataset_explorer,
    render_dashboard,
    render_add_startup,
    render_prediction,
    render_growth_prediction,
    render_recommendations,
    render_idea_validator,
    render_competitor_benchmarking,
    render_runway_simulator,
    render_mentor_chatbot,
)
from pages.investor_pages import (
    render_investor_home,
    render_all_startups,
    render_startup_analysis,
    render_founder_pitches,
    render_comparison,
    render_chatbot,
)

# ─────────────────────────────────────────
# Page configuration
# ─────────────────────────────────────────
st.set_page_config(
    page_title="StartupSense AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)
# ─────────────────────────────────────────────
# GLOBAL CSS  — Dark editorial / brutalist-tech
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@300;400;600;700&family=Syne:wght@400;600;700;800&display=swap');

:root {
    --bg:        #07080d;
    --bg2:       #0d0f17;
    --bg3:       #131620;
    --border:    #1e2235;
    --border2:   #2a2f4a;
    --accent:    #6c63ff;
    --accent2:   #ff6584;
    --accent3:   #43e8ac;
    --accent4:   #ffb347;
    --text:      #e4e8f5;
    --muted:     #6b738f;
    --success:   #43e8ac;
    --danger:    #ff4d6d;
    --warning:   #ffb347;
}

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background: var(--bg) !important;
    color: var(--text) !important;
}

.stApp { background: var(--bg) !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--bg2) !important;
    border-right: 1px solid var(--border) !important;
}

/* ── Metrics ── */
[data-testid="metric-container"] {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 16px 20px !important;
    transition: border-color 0.2s;
}
[data-testid="metric-container"]:hover { border-color: var(--accent) !important; }
[data-testid="metric-container"] label {
    color: var(--muted) !important;
    font-size: 10px !important;
    letter-spacing: 2px !important;
    font-family: 'JetBrains Mono', monospace !important;
    text-transform: uppercase !important;
}
[data-testid="stMetricValue"] {
    color: var(--text) !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 28px !important;
    font-weight: 700 !important;
}
[data-testid="stMetricDelta"] { font-family: 'JetBrains Mono', monospace !important; }

/* ── Headings ── */
h1 { font-family: 'Syne', sans-serif !important; font-size: 42px !important;
     font-weight: 800 !important; color: var(--text) !important; letter-spacing: -1.5px !important; }
h2 { font-family: 'Syne', sans-serif !important; font-weight: 700 !important; color: var(--text) !important; }
h3 { font-family: 'Space Grotesk', sans-serif !important; color: var(--muted) !important;
     font-weight: 500 !important; font-size: 13px !important; letter-spacing: 2px !important; text-transform: uppercase; }

/* ── Inputs ── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 14px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(108,99,255,0.2) !important;
}
.stSelectbox > div > div,
.stMultiSelect > div {
    background: var(--bg3) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
}

/* ── Buttons ── */
.stButton > button {
    background: var(--accent) !important;
    color: #fff !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 14px !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.5rem 1.5rem !important;
    transition: all 0.2s ease !important;
    letter-spacing: 0.3px !important;
}
.stButton > button:hover {
    background: #7d75ff !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 20px rgba(108,99,255,0.35) !important;
}
.stDownloadButton > button {
    background: transparent !important;
    color: var(--accent3) !important;
    border: 1px solid var(--accent3) !important;
    border-radius: 8px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 12px !important;
}

/* ── Alerts ── */
.stSuccess { background: rgba(67,232,172,0.08) !important; border-left: 3px solid var(--success) !important; border-radius: 8px !important; }
.stError   { background: rgba(255,77,109,0.08) !important; border-left: 3px solid var(--danger) !important;  border-radius: 8px !important; }
.stWarning { background: rgba(255,179,71,0.08) !important; border-left: 3px solid var(--warning) !important; border-radius: 8px !important; }
.stInfo    { background: rgba(108,99,255,0.08) !important; border-left: 3px solid var(--accent) !important;  border-radius: 8px !important; }

/* ── DataFrames ── */
[data-testid="stDataFrame"] {
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    overflow: hidden !important;
}

/* ── Slider ── */
[data-testid="stSlider"] > div > div > div { background: var(--accent) !important; }

/* ─── Custom Components ─── */
.page-header {
    padding: 12px 0 8px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 28px;
}
.page-title {
    font-family: 'Syne', sans-serif;
    font-size: 36px;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -1px;
    line-height: 1.1;
}
.page-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: var(--muted);
    letter-spacing: 3px;
    margin-top: 6px;
    text-transform: uppercase;
}
.section-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 9px;
    font-weight: 600;
    color: var(--accent);
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 14px;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
}
.stat-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    transition: border-color 0.2s, transform 0.2s;
}
.stat-card:hover { border-color: var(--border2); transform: translateY(-2px); }

.verdict-success {
    background: rgba(67,232,172,0.06);
    border: 1px solid rgba(67,232,172,0.3);
    border-radius: 16px;
    padding: 28px;
    text-align: center;
}
.verdict-fail {
    background: rgba(255,77,109,0.06);
    border: 1px solid rgba(255,77,109,0.3);
    border-radius: 16px;
    padding: 28px;
    text-align: center;
}
.verdict-title { font-family: 'Syne', sans-serif; font-size: 26px; font-weight: 800; letter-spacing: -0.5px; }
.verdict-sub   { font-family: 'JetBrains Mono', monospace; font-size: 12px; margin-top: 8px; letter-spacing: 2px; }

/* ── Chat Styles ── */
.chat-wrapper {
    height: 520px;
    overflow-y: auto;
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px 24px;
    margin-bottom: 14px;
    scroll-behavior: smooth;
}
.msg-user {
    display: flex;
    justify-content: flex-end;
    margin-bottom: 14px;
}
.msg-ai {
    display: flex;
    justify-content: flex-start;
    margin-bottom: 14px;
}
.bubble-user {
    background: var(--accent);
    color: #fff;
    border-radius: 16px 16px 4px 16px;
    padding: 12px 16px;
    max-width: 75%;
    font-size: 14px;
    line-height: 1.5;
    font-family: 'Space Grotesk', sans-serif;
}
.bubble-ai {
    background: var(--bg3);
    border: 1px solid var(--border);
    color: var(--text);
    border-radius: 16px 16px 16px 4px;
    padding: 12px 16px;
    max-width: 80%;
    font-size: 14px;
    line-height: 1.6;
    font-family: 'Space Grotesk', sans-serif;
}
.bubble-ai code {
    background: rgba(108,99,255,0.15);
    color: var(--accent);
    padding: 1px 5px;
    border-radius: 4px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px;
}
.avatar-ai {
    width: 32px; height: 32px;
    background: linear-gradient(135deg, var(--accent), var(--accent2));
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 14px;
    margin-right: 10px;
    flex-shrink: 0;
    margin-top: 2px;
}
.typing-indicator {
    display: flex; gap: 4px; padding: 12px 16px;
    background: var(--bg3); border: 1px solid var(--border);
    border-radius: 16px 16px 16px 4px; width: fit-content;
}
.typing-indicator span {
    width: 7px; height: 7px; background: var(--muted);
    border-radius: 50%; animation: bounce 1.4s infinite;
}
.typing-indicator span:nth-child(2) { animation-delay: 0.2s; }
.typing-indicator span:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce { 0%,60%,100%{transform:translateY(0)} 30%{transform:translateY(-8px)} }

.chip {
    display: inline-block;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.5px;
    border: 1px solid;
}
.chip-success { background: rgba(67,232,172,0.1); color: var(--success); border-color: rgba(67,232,172,0.3); }
.chip-danger  { background: rgba(255,77,109,0.1); color: var(--danger);  border-color: rgba(255,77,109,0.3); }
.chip-accent  { background: rgba(108,99,255,0.1); color: var(--accent);  border-color: rgba(108,99,255,0.3); }

/* Auth */
.auth-wrap {
    background: var(--bg2);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 40px 36px 32px;
    box-shadow: 0 24px 80px rgba(0,0,0,0.5);
}
.auth-title {
    font-family: 'Syne', sans-serif;
    font-size: 28px;
    font-weight: 800;
    color: var(--text);
    letter-spacing: -0.5px;
    margin-bottom: 4px;
}
.auth-sub {
    font-family: 'JetBrains Mono', monospace;
    font-size: 10px;
    color: var(--muted);
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 28px;
}
.social-btn-row {
    display: flex;
    gap: 10px;
    margin-bottom: 20px;
    justify-content: center;
}

.social-btn {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 11px 10px;
    border-radius: 10px;
    border: 1px solid;
    font-family: 'Rajdhani', sans-serif;
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 0.5px;
    cursor: pointer;
    text-decoration: none !important;
    transition: all 0.2s ease;
    white-space: nowrap;
}

.social-btn-google {
    background: linear-gradient(135deg, #1a0e0e, #2a1212);
    border-color: #c1392b44;
    color: #e8c5c0 !important;
}
.social-btn-google:hover {
    background: linear-gradient(135deg, #2a1212, #3a1818);
    border-color: #EA4335;
    box-shadow: 0 0 18px #EA433533;
    color: #ffffff !important;
}

.social-btn-github {
    background: linear-gradient(135deg, #0e0e0e, #1a1a1a);
    border-color: #44444466;
    color: #c8d0d8 !important;
}
.social-btn-github:hover {
    background: linear-gradient(135deg, #1a1a1a, #222);
    border-color: #aaaaaa;
    box-shadow: 0 0 18px #ffffff22;
    color: #ffffff !important;
}

.social-btn-facebook {
    background: linear-gradient(135deg, #0a0f1f, #0d1530);
    border-color: #1877F244;
    color: #98b4e8 !important;
}
.social-btn-facebook:hover {
    background: linear-gradient(135deg, #0d1530, #102040);
    border-color: #1877F2;
    box-shadow: 0 0 18px #1877F233;
    color: #ffffff !important;
}
.or-divider {
    display: flex;
    align-items: center;
    gap: 12px;
    margin: 18px 0;
    color: #1a3a55;
    font-size: 11px;
    letter-spacing: 2px;
    font-family: 'Rajdhani', sans-serif;
}
.or-divider::before,
.or-divider::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, transparent, #0d3355, transparent);
}

.auth-footer {
    text-align: center;
    margin-top: 18px;
    font-family: 'Rajdhani', sans-serif;
    font-size: 12px;
    color: #2a5a7a;
    letter-spacing: 1px;
}

.auth-footer a {
    color: #00d4ff !important;
    text-decoration: none;
    font-weight: 600;
}

.oauth-info {
    background: #001020;
    border: 1px solid #00d4ff22;
    border-radius: 8px;
    padding: 10px 14px;
    margin-top: 14px;
    font-size: 11px;
    color: #2a6a8a;
    font-family: 'Rajdhani', sans-serif;
    letter-spacing: 0.5px;
    text-align: center;
}

.tag-pill {
    display: inline-block;
    background: #001f35;
    color: #00d4ff;
    border: 1px solid #00d4ff33;
    border-radius: 20px;
    padding: 3px 14px;
    font-size: 11px;
    font-weight: 600;
    margin-right: 6px;
    letter-spacing: 1px;
    font-family: 'Rajdhani', sans-serif;
}

.section-header {
    font-family: 'Orbitron', monospace;
    font-size: 13px;
    font-weight: 600;
    color: #00d4ff;
    letter-spacing: 3px;
    text-transform: uppercase;
    border-bottom: 1px solid #0d3355;
    padding-bottom: 8px;
    margin-bottom: 16px;
}

.glow-div {
    height: 1px;
    background: linear-gradient(90deg, transparent, #00d4ff55, transparent);
    margin: 24px 0;
}

@keyframes borderPulse {
    0%, 100% { box-shadow: 0 0 30px #00b4ff10, inset 0 1px 0 #1a4a6a44; }
    50%       { box-shadow: 0 0 50px #00b4ff28, inset 0 1px 0 #1a4a6a44; }
}

.auth-card { animation: borderPulse 4s ease-in-out infinite; }
</style>
""", unsafe_allow_html=True)



# ─────────────────────────────────────────
# Auth gate
# ─────────────────────────────────────────
if not auth.is_logged_in():
    auth.login_page()
    st.stop()

# ─────────────────────────────────────────
# Sidebar brand + user info
# ─────────────────────────────────────────
user  = auth.current_user()
role  = user.get("role", "")
name  = user.get("name", "User")

with st.sidebar:
    st.title("🚀 StartupSense AI")
    st.info(f"Logged in as: **{name}**\nRole: **{role}**")
    st.divider()

    # ── Navigation menus ──────────────────
    if role == "Startup Owner":
        selected = option_menu(
            menu_title="Navigation",
            options=[
                "Home", "Idea Validator", "Dashboard", 
                "Add Startup", "Prediction", "Growth Prediction", 
                "Competitor Benchmarking", "Runway Simulator", 
                "Recommendations", "Startup Mentor", "Dataset Explorer", 
                "Profile & Settings",
            ],
            icons=[
                "house-fill", "lightbulb", "bar-chart-fill",
                "building", "robot", "graph-up-arrow",
                "trophy", "wallet",
                "stars", "chat-dots", "table",
                "gear-fill",
            ],
            menu_icon="cast",
            default_index=0,
        )
    else:  # Investor
        selected = option_menu(
            menu_title="Navigation",
            options=[
                "Home", "All Startups", "Startup Analysis", "Founder Pitches",
                "Comparison", "AI Chatbot", "Profile & Settings",
            ],
            icons=[
                "house-fill", "grid-fill", "search", "briefcase-fill",
                "bar-chart-line-fill", "robot", "gear-fill",
            ],
            menu_icon="cast",
            default_index=0,
        )


# ─────────────────────────────────────────
# Route to the correct page
# ─────────────────────────────────────────

# ── Startup Owner routes ──────────────────────
if role == "Startup Owner":
    if selected == "Home":
        render_home()
    elif selected == "Idea Validator":
        render_idea_validator()
    elif selected == "Dataset Explorer":
        render_dataset_explorer()
    elif selected == "Dashboard":
        render_dashboard()
    elif selected == "Add Startup":
        render_add_startup(user.get("email", ""))
    elif selected == "Prediction":
        render_prediction()
    elif selected == "Growth Prediction":
        render_growth_prediction()
    elif selected == "Competitor Benchmarking":
        render_competitor_benchmarking()
    elif selected == "Runway Simulator":
        render_runway_simulator()
    elif selected == "Recommendations":
        render_recommendations()
    elif selected == "Startup Mentor":
        render_mentor_chatbot()
    elif selected == "Profile & Settings":
        auth.profile_settings_page()

# EOF

# ── Investor routes ───────────────────────────
else:
    if selected == "Home":
        render_investor_home()
    elif selected == "All Startups":
        render_all_startups()
    elif selected == "Startup Analysis":
        render_startup_analysis()
    elif selected == "Founder Pitches":
        render_founder_pitches()
    elif selected == "Comparison":
        render_comparison()
    elif selected == "AI Chatbot":
        render_chatbot()
    elif selected == "Profile & Settings":
        auth.profile_settings_page()
