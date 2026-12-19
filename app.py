from presentation import ui as st, install_styles, money
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
import html
from research_controls import (render_research_options, render_research_results,
                               render_ceres_and_composition)

# Import your asteroid model functions
try:
    from asteroid_main_driver import (
        find_profitable_asteroids,
        quick_screen_analysis,
        analyze_asteroid,
        analyze_all_scenarios,
        batch_run,
        multi_sensitivity_run,
        classify_asteroid_sbdb,
        compute_economics_enhanced,
        discounted_terminal_revenue,
        refresh_financial_diagnostics,
        STARSHIP_READINESS,
        STARSHIP_READINESS_AS_OF,
        load_asteroid_inputs,
        KNOWN_PGM_DATA,
        LAUNCH_COST_PROFILES,
        PROPULSION_ARCHITECTURES,
        RETURN_ARCHITECTURES,
        MARKET_ROUTES, MARKET_LABELS, ROUTE_LIMITS, KNOWN_ASTEROID_TYPES,
        mission_assessment, ai_summary_available, generate_breakeven_ai_summary,
        calculate_water_revenue_by_destination, analyze_breakeven,
        MODEL_SOURCES,
        WATER_MARKET_BY_DESTINATION,  # Phase 1
        LUNAR_WATER_PRICE_CASES,
        SPACECRAFT_CAPEX,  # Phase 1
        PGM_ANNUAL_PRODUCTION,  # For market calculations
        PGM_PRICES,  # For price comparisons
        PGM_PRICE_BANDS,
        PGM_ABSORPTION_CASES,
        PGM_RATIOS,  # For metal breakdown
        compare_refinery_scenarios,  # Phase 3.1
        CAPTURE_TECHNOLOGIES,  # Phase 3.2
        compare_capture_methods,  # Phase 3.2
        compare_propellant_strategies,  # Phase 3.3
        plot_3d_sensitivity_surface,
        plot_orbital_map_3d,
        plot_profitability_heatmap_interactive,
        plot_multi_asteroid_dashboard
    )
except ImportError as e:
    st.error(f"Cannot import asteroid_main_driver.py: {e}")
    st.info("Make sure asteroid_main_driver.py is in the same folder as app.py")
    st.stop()

# Page config
st.set_page_config(
    page_title="Asteroid Mining Economics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional + Unique Theme - Subtle Space Aesthetics (Phase 2 Refined)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Space+Grotesk:wght@400;500;600;700&display=swap');
    
    /* ========================================
       CORE LAYOUT - Professional with Subtle Space Background
       ======================================== */
    
    .stApp {
        background: 
            linear-gradient(135deg, 
                rgba(10, 14, 20, 0.97) 0%, 
                rgba(15, 20, 30, 0.95) 50%,
                rgba(10, 14, 20, 0.97) 100%
            ),
            url('https://images.unsplash.com/photo-1419242902214-272b3f66ee7a?w=1920&q=80');
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        letter-spacing: -0.01em;
    }
    
    /* Headers with subtle gradient accent */
    .main-header {
        font-family: 'Space Grotesk', 'Inter', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #e8eaed 0%, #58a6ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: left;
        margin: 1.5rem 0 0.5rem 0;
        letter-spacing: -0.02em;
        border-bottom: 2px solid #30363d;
        padding-bottom: 0.8rem;
        animation: subtle-glow 4s ease-in-out infinite;
    }
    
    @keyframes subtle-glow {
        0%, 100% { filter: drop-shadow(0 0 20px rgba(88, 166, 255, 0.15)); }
        50% { filter: drop-shadow(0 0 30px rgba(88, 166, 255, 0.25)); }
    }
    
    .sub-header {
        font-size: 0.95rem;
        color: #9aa0a6;
        text-align: left;
        margin-bottom: 2rem;
        font-weight: 400;
        letter-spacing: 0;
    }
    
    /* ========================================
       SIDEBAR - Accent Color Stripe
       ======================================== */
    
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg,
            rgba(13, 17, 23, 0.98) 0%,
            rgba(13, 17, 23, 0.98) 100%
        );
        border-right: 3px solid;
        border-image: linear-gradient(180deg, #58a6ff 0%, #1f6feb 50%, #0969da 100%) 1;
    }
    
    [data-testid="stSidebar"] * {
        color: #c9d1d9 !important;
    }
    
    [data-testid="stSidebar"] .stSelectbox label,
    [data-testid="stSidebar"] .stRadio label {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #58a6ff !important;
        margin-bottom: 0.4rem;
    }
    
    [data-testid="stSidebar"] hr {
        border-color: #30363d;
        margin: 1.5rem 0;
        border-image: linear-gradient(90deg, transparent 0%, #58a6ff 50%, transparent 100%) 1;
    }
    
    /* ========================================
       TABS - Accent Bottom Border Animation
       ======================================== */
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background: linear-gradient(180deg, 
            rgba(22, 27, 34, 0.9) 0%, 
            rgba(22, 27, 34, 0.7) 100%
        );
        border-bottom: 1px solid #30363d;
        padding: 0;
        backdrop-filter: blur(10px);
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        background-color: transparent;
        border: none;
        border-bottom: 2px solid transparent;
        color: #8b949e;
        font-size: 0.85rem;
        font-weight: 500;
        padding: 0 1.5rem;
        letter-spacing: 0.02em;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: linear-gradient(180deg, 
            rgba(88, 166, 255, 0.05) 0%, 
            transparent 100%
        );
        color: #c9d1d9;
    }
    
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(180deg, 
            rgba(88, 166, 255, 0.1) 0%, 
            transparent 100%
        );
        color: #58a6ff;
        border-bottom-color: #58a6ff;
        animation: tab-slide-in 0.3s ease;
    }
    
    @keyframes tab-slide-in {
        from { border-bottom-color: transparent; }
        to { border-bottom-color: #58a6ff; }
    }
    
    /* ========================================
       BUTTONS - Gradient with Shine Effect
       ======================================== */
    
    .stButton > button {
        background: linear-gradient(135deg, #238636 0%, #2ea043 100%);
        color: #ffffff;
        border: 1px solid #2ea043;
        border-radius: 6px;
        font-size: 0.9rem;
        font-weight: 500;
        padding: 0.65rem 1.5rem;
        letter-spacing: 0;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, 
            transparent 0%, 
            rgba(255, 255, 255, 0.2) 50%, 
            transparent 100%
        );
        transition: left 0.5s ease;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #2ea043 0%, #3fb950 100%);
        border-color: #3fb950;
        box-shadow: 0 0 20px rgba(46, 160, 67, 0.4);
        transform: translateY(-1px);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* ========================================
       INPUT FIELDS - Glow on Focus
       ======================================== */
    
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stTextArea textarea {
        background: rgba(13, 17, 23, 0.6);
        border: 1px solid #30363d;
        border-radius: 6px;
        color: #c9d1d9;
        font-size: 0.9rem;
        padding: 0.6rem 0.8rem;
        transition: all 0.3s ease;
        backdrop-filter: blur(5px);
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stTextArea textarea:focus {
        border-color: #58a6ff;
        background: rgba(13, 17, 23, 0.8);
        box-shadow: 0 0 0 3px rgba(88, 166, 255, 0.15),
                    0 0 20px rgba(88, 166, 255, 0.2);
    }
    
    /* ========================================
       SELECTBOX - Glass Effect
       ======================================== */
    
    .stSelectbox > div > div {
        background: rgba(13, 17, 23, 0.6);
        border: 1px solid #30363d;
        border-radius: 6px;
        backdrop-filter: blur(5px);
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        border-color: #58a6ff;
        box-shadow: 0 0 15px rgba(88, 166, 255, 0.15);
    }
    
    /* ========================================
       METRICS - Animated with Gradient
       ======================================== */
    
    [data-testid="stMetricValue"] {
        font-size: 1.8rem;
        font-weight: 600;
        background: linear-gradient(135deg, #e8eaed 0%, #58a6ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-family: 'IBM Plex Mono', monospace;
        animation: metric-appear 0.5s ease;
    }
    
    @keyframes metric-appear {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 0.75rem;
        font-weight: 500;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* ========================================
       ALERT BOXES - Slide-in Animation
       ======================================== */
    
    .stAlert {
        background: rgba(22, 27, 34, 0.8);
        border: 1px solid #30363d;
        border-left-width: 4px;
        border-radius: 6px;
        padding: 1rem;
        backdrop-filter: blur(10px);
        animation: alert-slide-in 0.3s ease;
    }

    .ai-analysis {
        background: rgba(22, 27, 34, 0.8);
        border: 1px solid #30363d;
        border-left: 4px solid #58a6ff;
        border-radius: 6px;
        color: #c9d1d9;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        font-size: 0.9rem;
        font-weight: 400;
        line-height: 1.6;
        padding: 1rem;
        white-space: pre-wrap;
    }
    
    @keyframes alert-slide-in {
        from { opacity: 0; transform: translateX(-10px); }
        to { opacity: 1; transform: translateX(0); }
    }
    
    .stSuccess {
        border-left-color: #2ea043;
        background: linear-gradient(90deg, 
            rgba(46, 160, 67, 0.15) 0%, 
            rgba(22, 27, 34, 0.8) 10%
        );
    }
    
    .stInfo {
        border-left-color: #58a6ff;
        background: linear-gradient(90deg, 
            rgba(88, 166, 255, 0.15) 0%, 
            rgba(22, 27, 34, 0.8) 10%
        );
    }
    
    .stWarning {
        border-left-color: #d29922;
        background: linear-gradient(90deg, 
            rgba(210, 153, 34, 0.15) 0%, 
            rgba(22, 27, 34, 0.8) 10%
        );
    }
    
    .stError {
        border-left-color: #f85149;
        background: linear-gradient(90deg, 
            rgba(248, 81, 73, 0.15) 0%, 
            rgba(22, 27, 34, 0.8) 10%
        );
    }
    
    /* ========================================
       TABLES - Hover Row Animation
       ======================================== */
    
    .stDataFrame thead tr th {
        background: linear-gradient(180deg, 
            rgba(22, 27, 34, 0.9) 0%, 
            rgba(22, 27, 34, 0.7) 100%
        ) !important;
        color: #58a6ff !important;
        font-weight: 600;
        text-transform: uppercase;
        font-size: 0.75rem;
        letter-spacing: 0.05em;
        padding: 0.75rem !important;
        border-bottom: 2px solid #58a6ff !important;
    }
    
    .stDataFrame tbody tr {
        border-bottom: 1px solid #21262d !important;
        transition: all 0.2s ease;
    }
    
    .stDataFrame tbody tr:hover {
        background: linear-gradient(90deg, 
            rgba(88, 166, 255, 0.1) 0%, 
            transparent 100%
        ) !important;
        transform: translateX(3px);
    }
    
    .stDataFrame tbody tr td {
        padding: 0.65rem !important;
        color: #c9d1d9 !important;
        font-family: 'IBM Plex Mono', monospace;
        font-size: 0.85rem;
    }
    
    /* ========================================
       CHECKBOXES
       ======================================== */
    
    .stCheckbox > label {
        font-size: 0.9rem;
        color: #c9d1d9;
        transition: color 0.2s ease;
    }
    
    .stCheckbox > label:hover {
        color: #58a6ff;
    }
    
    /* ========================================
       SLIDERS - Gradient Track
       ======================================== */
    
    .stSlider > div > div > div > div {
        background: linear-gradient(135deg, #58a6ff 0%, #1f6feb 100%);
        box-shadow: 0 0 10px rgba(88, 166, 255, 0.3);
    }
    
    /* ========================================
       EXPANDERS - Smooth Animation
       ======================================== */
    
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, 
            rgba(22, 27, 34, 0.8) 0%, 
            rgba(22, 27, 34, 0.6) 100%
        );
        border: 1px solid #30363d;
        border-radius: 6px;
        font-size: 0.9rem;
        font-weight: 500;
        color: #c9d1d9;
        transition: all 0.3s ease;
        backdrop-filter: blur(5px);
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, 
            rgba(88, 166, 255, 0.1) 0%, 
            rgba(22, 27, 34, 0.8) 100%
        );
        border-color: #58a6ff;
        box-shadow: 0 0 15px rgba(88, 166, 255, 0.15);
    }
    
    .streamlit-expanderContent {
        background: rgba(13, 17, 23, 0.6);
        border: 1px solid #30363d;
        border-top: none;
        border-radius: 0 0 6px 6px;
        backdrop-filter: blur(5px);
    }
    
    /* ========================================
       PLOTLY CHARTS - Glassmorphism
       ======================================== */
    
    .js-plotly-plot {
        border-radius: 6px;
        background: rgba(22, 27, 34, 0.6) !important;
        backdrop-filter: blur(10px);
        border: 1px solid #30363d;
    }
    
    /* ========================================
       MARKDOWN - Gradient Headers & Animated Links
       ======================================== */
    
    .stMarkdown h1, .stMarkdown h2, .stMarkdown h3 {
        background: linear-gradient(135deg, #e8eaed 0%, #58a6ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 600;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
    }
    
    .stMarkdown h3 {
        font-size: 1.4rem;
        border-bottom: 1px solid #30363d;
        padding-bottom: 0.5rem;
    }
    
    .stMarkdown a {
        color: #58a6ff;
        text-decoration: none;
        transition: all 0.2s ease;
        position: relative;
    }
    
    .stMarkdown a::after {
        content: '';
        position: absolute;
        bottom: -2px;
        left: 0;
        width: 0;
        height: 2px;
        background: linear-gradient(90deg, #58a6ff 0%, #1f6feb 100%);
        transition: width 0.3s ease;
    }
    
    .stMarkdown a:hover::after {
        width: 100%;
    }
    
    .stMarkdown code {
        background: rgba(22, 27, 34, 0.8);
        color: #79c0ff;
        padding: 0.2em 0.4em;
        border-radius: 3px;
        font-family: 'IBM Plex Mono', monospace;
        border: 1px solid #30363d;
    }
    
    /* ========================================
       DIVIDERS - Gradient
       ======================================== */
    
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, 
            transparent 0%, 
            #58a6ff 50%, 
            transparent 100%
        );
        margin: 2rem 0;
    }
    
    /* ========================================
       SCROLLBAR - Styled
       ======================================== */
    
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(13, 17, 23, 0.6);
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #58a6ff 0%, #1f6feb 100%);
        border-radius: 5px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #1f6feb 0%, #0969da 100%);
    }
    
</style>
""", unsafe_allow_html=True)
install_styles()

# Keep displayed results synchronized with the active scenario.
def invalidate_analysis():
    st.session_state.pop('analysis_results', None)
    st.session_state.pop('analysis_complete', None)
    st.session_state.pop('multi_mission_results', None)
    st.session_state.pop('mission_ai_text', None)


def reset_asteroid_market():
    invalidate_analysis()
    value = st.session_state.main_asteroid_input.strip().casefold()
    # Show controls for known profiles immediately. JPL classification on
    # Run remains authoritative for the actual calculation.
    kind = next((t for name, t in KNOWN_ASTEROID_TYPES.items()
                 if value in (name.casefold(), *name.casefold().split(' ', 1))), None)
    st.session_state['temp_asteroid_type'] = kind
    st.session_state['target_market'] = 'Lunar_Orbit' if kind == 'C' else 'Earth_Surface'



UI_HELP = {
    'asteroid': "Enter a JPL-recognized number, name, or provisional designation, such as 101955 Bennu, 162173 Ryugu, or 3554 Amun. The model retrieves its orbit and available physical data from NASA/JPL.",
    'cost_scenario': "Select the launch-cost environment. Current uses the published Falcon 9 rideshare benchmark; Starship and Future are modeled sensitivity cases, not quoted commercial prices.",
    'advanced': "Show assumptions that are useful for sensitivity testing but are not needed for a first analysis. Leave this off to run the documented baseline case.",
    'propulsion': "Select the in-space propulsion system. Chemical is faster but propellant-intensive; solar electric uses far less propellant but lengthens the trip; hybrid divides the modeled delta-v between both systems.",
    'return': "Choose how mined material reaches its economic destination. This adds the cargo vehicle, return propulsion, support launch, operations, and—when applicable—Earth reentry costs. 'No bulk return' is intentionally incomplete and should not be used for a viability claim.",
    'target_market': "Choose where the buyer takes delivery. The market sets pricing and demand. The compatible cargo routes below determine transportation costs and timing.",
    'regolith': "Total asteroid material processed during one mission. Increasing scale can raise recovered resources, but it also increases mining time, processing hardware, storage, and transportation requirements.",
    'hydrated_fraction': "Share of regolith made of minerals that contain structurally bound water. This is mineral abundance—not water mass—and does not directly enter saleable-water mass.",
    'water_content': "Bulk water-equivalent mass fraction of the processed regolith. The Bennu-inspired default is 7.5%, with 3% and 12% useful sensitivity bounds.",
    'liberation_yield': "Share of contained water released from the feed during heating or optical processing.",
    'capture_efficiency': "Share of liberated vapor successfully captured rather than lost or deposited on equipment.",
    'processing_uptime': "Fraction of the operating period during which the extraction and capture system is producing usable water.",
    'pgm_yield': "Share of platinum-group metals in the processed material that is successfully concentrated and recovered after mining and refining losses.",
    'pgm_grade': "Assumed combined platinum-group-metal concentration in parts per million of processed regolith. This is highly uncertain for asteroids without direct samples.",
    'mining_rate': "Average regolith throughput per operating day. It directly changes mining duration and therefore the time before revenue is received.",
    'refinery': "Add an orbital processing facility that returns concentrated product instead of bulk regolith. The model includes refinery capital and operating costs as well as reduced transported mass.",
    'missions': "Number of missions expected to share reusable infrastructure costs. This amortizes refinery or depot capital; it is not a guarantee that every mission succeeds.",
    'depot': "Enable water electrolysis, cryogenic storage, and transfer infrastructure. A depot only creates value when produced propellant displaces a modeled Earth-supplied propellant requirement.",
    'depot_location': "LEO is easier to service from Earth; cislunar space is positioned for lunar and deep-space traffic. Location changes infrastructure cost and the assumed value of avoided Earth supply.",
    'water_allocation': "Percentage of recovered water converted to hydrogen/oxygen propellant. Allocated water is removed from sale volume, so increasing this value can either improve or reduce NPV depending on avoided supply cost and depot expense.",
    'discount_rate': "Annual real discount rate used to convert future revenues into present value. Higher rates penalize long missions more strongly.",
    'price_multiplier': "Stress-test resource prices relative to the model's baseline after its normal market-impact calculation. 1.0 leaves baseline prices unchanged.",
    'pgm_price_case': "Platinum sensitivity case. The $1,806/oz reference is bracketed by $1,500 and $2,900 cases; other PGM references are unchanged.",
    'pgm_absorption': "If annual returned metal exceeds 1% of its market, value it at 100%, 50%, or 25% of spot. These are stress cases, not estimated elasticities.",
    'lunar_water_case': "Scenario value for water delivered to the lunar surface. $100,000/kg is an imported-cargo benchmark and should not be interpreted as a guaranteed water price.",
}


# Sidebar
with st.sidebar:
    st.markdown("#### COST SCENARIO")
    active_sidebar_scenario = st.session_state.get('cost_scenario_selector', 'current')
    st.caption(LAUNCH_COST_PROFILES[active_sidebar_scenario]['label'])
    st.caption("Select the active scenario in the Analysis controls.")
    
    st.markdown("---")
    
    st.markdown("""
    <div style='font-size: 0.75rem; color: #58a6ff; margin-top: 3rem;'>
    <p style='margin-bottom: 0.5rem; font-weight: 700; letter-spacing: 0.1em;'>DATA SOURCES</p>
    <p style='color: #8b949e; line-height: 1.8; font-weight: 500;'>
    NASA SBDB<br>
    Mission Data<br>
    Spectral Surveys<br>
    Meteorite Analogs
    </p>
    </div>
    """, unsafe_allow_html=True)

# Main header - professional style
st.markdown('<div class="main-header">Asteroid Mining Economics</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Quantitative analysis platform for space resource extraction ventures</div>', unsafe_allow_html=True)

# Create tabs (Phase 1: Removed SENSITIVITY - now integrated in ANALYSIS)
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "MISSION",
    "RESULT DETAILS",
    "DISCOVER", 
    "COMPARE",
    "VISUAL TOOLS",
    "METHODS & DATA"
])

# ============================================================================
# TAB 1: INTERACTIVE ANALYSIS (Phase 1 Enhanced + Integrated Sensitivity)
# ============================================================================
with tab1:
    st.markdown("### MISSION ANALYSIS")
    with st.expander("How to use this page"):
        st.markdown("""
        1. Enter an asteroid recognized by JPL.
        2. Choose a target market and a compatible delivery architecture, then check the launch and propulsion assumptions.
        3. Run the baseline first. Open **Advanced assumptions** only when testing a specific hypothesis.
        4. Read NPV together with the data source, transportation status, market share, and mission duration.

        A positive result is a scenario outcome—not proof that a mission is technically or commercially ready.
        """)
    
    # Main inputs in columns
    col1, col2, col3 = st.columns([2, 1, 1.4])
    
    with col1:
        asteroid_name = st.text_input(
            "ASTEROID DESIGNATION",
            value="3554 Amun",
            placeholder="Enter asteroid name or number...",
            key="main_asteroid_input",
            on_change=reset_asteroid_market,
            help=UI_HELP['asteroid']
        )
    
    with col2:
        enable_advanced = st.checkbox("SHOW ADVANCED ASSUMPTIONS", value=False, help=UI_HELP['advanced'])

    with col3:
        cost_scenario = st.selectbox(
            "LAUNCH/COST SCENARIO",
            list(LAUNCH_COST_PROFILES.keys()),
            format_func=lambda scenario: LAUNCH_COST_PROFILES[scenario]['label'],
            key="cost_scenario_selector",
            on_change=invalidate_analysis,
            help=UI_HELP['cost_scenario']
        )

    market_col, architecture_col2 = st.columns(2)
    with market_col:
        target_market = st.selectbox(
            "Target market", list(MARKET_ROUTES), key="target_market",
            format_func=MARKET_LABELS.get, on_change=invalidate_analysis,
            help=UI_HELP['target_market'])
    with architecture_col2:
        return_architecture = st.selectbox(
            "RETURN / DELIVERY ARCHITECTURE", MARKET_ROUTES[target_market],
            format_func=lambda key: RETURN_ARCHITECTURES[key]['label'],
            key=f"route_{target_market}", help=UI_HELP['return'],
            on_change=invalidate_analysis)
    architecture_col1, architecture_col3 = st.columns(2)
    with architecture_col1:
        propulsion_architecture = st.selectbox(
            "IN-SPACE PROPULSION",
            list(PROPULSION_ARCHITECTURES.keys()),
            format_func=lambda key: PROPULSION_ARCHITECTURES[key]['label'],
            index=1,
            help=UI_HELP['propulsion'],
            on_change=invalidate_analysis,
        )
        st.caption(PROPULSION_ARCHITECTURES[propulsion_architecture]['evidence_status'])
        if cost_scenario in ('future_optimistic', 'extreme'):
            st.caption(f'Readiness evidence snapshot {STARSHIP_READINESS_AS_OF}: '
                       + ', '.join(k.replace('_', ' ') for k, v in STARSHIP_READINESS.items() if not v)
                       + ' remain unverified in this snapshot. This is a scenario, not available pricing.')
    with architecture_col3:
        capture_method = st.selectbox(
            "CAPTURE / EXTRACTION METHOD",
            list(CAPTURE_TECHNOLOGIES.keys()),
            format_func=lambda key: CAPTURE_TECHNOLOGIES[key]['name'],
            help=("Changes equipment mass, extraction throughput, recovery/retention, "
                  "technical-success probability, method CAPEX, and—where applicable—return propellant."),
            on_change=invalidate_analysis,
        )

    capture_diameter_m = None
    if capture_method != 'standard':
        capture_diameter_m = st.number_input(
            "MODELED ASTEROID DIAMETER FOR CAPTURE METHOD (M)",
            min_value=1.0, max_value=1_000_000.0, value=50.0, step=10.0,
            help="Used for capture-method applicability checks. This is a scenario input until a validated shape/diameter model is connected to the mission result."
        )
    
    market_options = {}
    water_target = st.session_state.get('temp_asteroid_type') == 'C'
    pending_type = ('temp_asteroid_type' in st.session_state
                    and st.session_state['temp_asteroid_type'] is None)
    if return_architecture == 'none':
        st.warning("Cost-only case. No bulk cargo delivery or sales are included.")
    elif target_market in ROUTE_LIMITS:
        st.warning("Speculative scenario. " + ROUTE_LIMITS[target_market])
        if target_market != 'Deep_Space':
            with st.expander("Final delivery assumptions"):
                st.caption("Uses the cislunar tug cost as a proxy. Enter only the extra leg beyond the transfer. "
                           "Zero leaves it out. Do not also enter these maneuvers under advanced logistics.")
                for name, label in (
                    ('final_leg_dv_kms', 'Additional cargo delta-v (km/s)'),
                    ('final_leg_days', 'Additional delivery time (days)'),
                    ('final_leg_cost', 'Additional hardware and service cost ($)')):
                    market_options[name] = st.number_input(
                        label, min_value=0.0, value=0.0, key=f'{target_market}_{name}',
                        on_change=invalidate_analysis)
    if return_architecture != 'none':
        if pending_type:
            st.caption("Run the first analysis to classify this target. Review the resource-specific assumptions after classification.")
        elif water_target:
            info = WATER_MARKET_BY_DESTINATION[target_market]
            if target_market == 'Earth_Surface':
                st.caption("The Earth scenario assumes no water sales.")
            elif target_market == 'Lunar_Surface':
                st.caption("The lunar surface uses a realized water price scenario. "
                           "Choose a price case under Advanced assumptions → Financial.")
            else:
                st.caption(f"Water price assumption of ${info['base_price_per_kg']:,}/kg before competition "
                           f"and saturation. Annual market capacity is {info['annual_market_capacity_kg']:,} kg.")
        elif target_market != 'Earth_Surface':
            st.caption("Off-Earth metal sales are speculative. The model credits no sales without a buyer.")
            with st.expander("Local metal buyer assumptions"):
                st.caption("The buyer purchases the recovered mix of platinum-group metals. "
                           "Annual demand caps sales. Neither Earth prices nor Earth demand apply.")
                for name, label in (('pgm_buyer_price_kg', 'Buyer price for mixed metals ($/kg)'),
                                    ('pgm_buyer_kg_year', 'Annual buyer demand (kg/year)')):
                    market_options[name] = st.number_input(
                        label, min_value=0.0, value=0.0, key=f'{target_market}_{name}',
                        on_change=invalidate_analysis)
        else:
            st.caption("Earth metal sales use the model’s platinum-group metal prices and demand limits.")

    # ===== ADVANCED PARAMETER CONTROLS =====
    param_overrides = {}
    
    if enable_advanced:
        st.markdown("---")
        st.markdown("### ADVANCED ASSUMPTIONS")
        st.caption("Change one assumption at a time when possible so its effect remains interpretable.")
        
        tab_params1, tab_params3, tab_params4 = st.tabs(["RESOURCE & OPERATIONS", "INFRASTRUCTURE", "FINANCIAL"])
        
        with tab_params1:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Target & Scale")
                param_overrides['regolith_kg'] = st.number_input(
                    "Scheduled Regolith Feed (kg; before downtime losses)",
                    min_value=1,
                    max_value=10_000_000,
                    value=2_000_000,
                    step=100_000,
                    help=UI_HELP['regolith']
                )

                param_overrides['mining_rate'] = st.number_input(
                    "Mining Rate (kg/day)",
                    min_value=100,
                    max_value=10_000,
                    value=2_000,
                    step=100,
                    help=UI_HELP['mining_rate']
                )
            
            with col2:
                st.markdown("#### Recovery Efficiency")
                if 'temp_asteroid_type' in st.session_state and st.session_state['temp_asteroid_type'] == 'C':
                    param_overrides['hydrated_mineral_fraction'] = st.slider(
                        "Hydrated Mineral Fraction (%; descriptive only)",
                        min_value=0, max_value=100, value=80, step=5,
                        help=UI_HELP['hydrated_fraction'])

                    param_overrides['water_content'] = st.slider(
                        "Bulk Water Abundance (%)",
                        min_value=1.0, max_value=15.0, value=7.5, step=0.5,
                        help=UI_HELP['water_content']
                    )

                    param_overrides['water_liberation_yield'] = st.slider(
                        "Water Liberation Yield (%)",
                        min_value=20, max_value=100, value=70, step=5,
                        help=UI_HELP['liberation_yield'] + ' Optical mode only; microwave uses its separate combined collection input.') / 100

                    param_overrides['water_capture_efficiency'] = st.slider(
                        "Vapor Capture Efficiency (%)",
                        min_value=20, max_value=100, value=75, step=5,
                        help=UI_HELP['capture_efficiency'] + ' Optical mode only; microwave uses its separate combined collection input.') / 100

                    param_overrides['water_processing_uptime'] = st.slider(
                        "Processing Uptime (%)",
                        min_value=20, max_value=100, value=95, step=5,
                        help=UI_HELP['processing_uptime']) / 100

                    effective_water_recovery = (
                        param_overrides['water_liberation_yield']
                        * param_overrides['water_capture_efficiency']
                        * param_overrides['water_processing_uptime'])
                    st.caption(
                        f"Effective process recovery before extraction-method effects: "
                        f"{effective_water_recovery:.1%}. Uptime reduces processed mass within the fixed campaign, not its duration. Hydrated-mineral fraction is descriptive only."
                    )
                else:
                    param_overrides['pgm_recovery_yield'] = st.slider(
                        "PGM Recovery Yield (%)",
                        min_value=30,
                        max_value=90,
                        value=60,
                        step=5,
                        help=UI_HELP['pgm_yield']
                    ) / 100
                    
                    param_overrides['pgm_ppm'] = st.number_input(
                        "PGM Grade (ppm)",
                        min_value=10,
                        max_value=500,
                        value=110,
                        step=10,
                        help=UI_HELP['pgm_grade']
                    )
        
        with tab_params3:
            st.markdown("### IN-SPACE INFRASTRUCTURE")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Orbital Refinery")
                param_overrides['use_orbital_refinery'] = st.checkbox(
                    "Enable Orbital Refinery",
                    value=False,
                    help=UI_HELP['refinery']
                )
                
                if param_overrides['use_orbital_refinery']:
                    param_overrides['expected_missions'] = st.slider(
                        "Expected Total Missions",
                        min_value=1,
                        max_value=50,
                        value=10,
                        help=UI_HELP['missions']
                    )
                    
                    st.info("""
                    **Orbital Refinery Benefits:**
                    - 10-100x mass reduction
                    - 90% lower reentry costs
                    - No terrestrial processing needed
                    - $1B capex amortized over missions
                    """)
                
            with col2:
                st.markdown("#### Propellant Depot (C-types)")
                if 'temp_asteroid_type' in st.session_state and st.session_state['temp_asteroid_type'] == 'C':
                    param_overrides['use_propellant_depot'] = st.checkbox(
                        "Use Propellant Depot",
                        value=False,
                        help=UI_HELP['depot']
                    )
                    
                    if param_overrides['use_propellant_depot']:
                        param_overrides['depot_type'] = st.radio(
                            "Depot Location",
                            ["Cislunar (L1/L2)", "LEO"],
                            help=UI_HELP['depot_location']
                        )
                        param_overrides['water_to_propellant_fraction'] = st.slider(
                            "Recovered water converted to propellant (%)",
                            min_value=0,
                            max_value=100,
                            value=25,
                            step=5,
                            help=UI_HELP['water_allocation']
                        ) / 100
                        
                        st.success("""
                        The model removes converted water from sales, adds depot cost, and
                        credits only propellant that actually displaces modeled Earth supply.
                        """)
                else:
                    st.caption("💧 Propellant depots only applicable to C-type (water-rich) asteroids")
                
                st.markdown("---")
                st.markdown("#### Technology Summary")
                active_tech = []
                if param_overrides.get('use_orbital_refinery'):
                    active_tech.append("🏭 Orbital Refinery")
                if param_overrides.get('use_propellant_depot'):
                    active_tech.append("🛢️ Propellant Depot")
                
                if active_tech:
                    st.info("**Active Technologies:**\n" + "\n".join([f"- {t}" for t in active_tech]))
                else:
                    st.caption("Using standard mission architecture")
        
        with tab_params4:
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Financial Parameters")
                param_overrides['discount_rate'] = st.slider(
                    "Discount Rate (%)",
                    min_value=5,
                    max_value=20,
                    value=10,
                    step=1,
                    help=UI_HELP['discount_rate']
                ) / 100
            
            with col2:
                st.markdown("#### Market Conditions")
                if not water_target and return_architecture in ('earth_raw', 'earth_refined'):
                    param_overrides['platinum_price_case'] = st.selectbox(
                        "Platinum Price Case",
                        list(PGM_PRICE_BANDS.keys()),
                        index=list(PGM_PRICE_BANDS.keys()).index('base'),
                        format_func=lambda key: PGM_PRICE_BANDS[key]['label'],
                        help=UI_HELP['pgm_price_case'], on_change=invalidate_analysis
                    )
                    param_overrides['pgm_absorption_case'] = st.selectbox(
                        "PGM Market-Absorption Case",
                        list(PGM_ABSORPTION_CASES.keys()),
                        index=list(PGM_ABSORPTION_CASES.keys()).index('half'),
                        format_func=lambda key: PGM_ABSORPTION_CASES[key]['label'],
                        help=UI_HELP['pgm_absorption'], on_change=invalidate_analysis
                    )
                elif water_target and target_market != 'Earth_Surface':
                    if target_market == 'Lunar_Surface':
                        param_overrides['lunar_water_price_case'] = st.selectbox(
                            "Lunar-Surface Water Price Case",
                            list(LUNAR_WATER_PRICE_CASES.keys()),
                            index=list(LUNAR_WATER_PRICE_CASES.keys()).index('base'),
                            format_func=lambda key: LUNAR_WATER_PRICE_CASES[key]['label'],
                            help=UI_HELP['lunar_water_case'], on_change=invalidate_analysis
                        )
                    param_overrides['water_price_multiplier'] = st.slider(
                        "Water Price Multiplier",
                        min_value=0.5,
                        max_value=2.0,
                        value=1.0,
                        step=0.1,
                        help=UI_HELP['price_multiplier'], on_change=invalidate_analysis
                    )
                else:
                    st.caption("See Target market above for the sales assumptions for this delivery route.")
        
        st.markdown("---")
    
    research_options = {}
    if enable_advanced:
        research_options = render_research_options(st.session_state.get('temp_asteroid_type'),
            param_overrides.get('pgm_recovery_yield', 0.6))
        render_ceres_and_composition(LAUNCH_COST_PROFILES[cost_scenario]['launch_cost_per_kg'])
    research_options.update(market_options)
    if 'water_price_multiplier' in param_overrides:
        research_options['water_price_multiplier'] = param_overrides['water_price_multiplier']

    # Analysis button
    analyze_button = st.button(
        "RUN MISSION ANALYSIS", width="stretch", type="primary",
        help="Retrieve the asteroid record, apply the selected architectures and assumptions, and calculate mission cost, revenue, NPV, ROI, and supporting diagnostics."
    )
    
    if analyze_button and asteroid_name:
        with st.spinner(f"Analyzing {asteroid_name} with custom parameters..."):
            try:
                t, s, alb, a, e, i = classify_asteroid_sbdb(asteroid_name)
                
                # Store type for destination selector
                st.session_state['temp_asteroid_type'] = t
                
                # Load base inputs
                df = load_asteroid_inputs(t, asteroid_name)
                
                # Apply parameter overrides if advanced mode is enabled
                if enable_advanced and param_overrides:
                    # Override the dataframe with custom parameters
                    for key, value in param_overrides.items():
                        # Map parameter names to dataframe names
                        param_map = {
                            'regolith_kg': 'Targeted Mined Regolith',
                            'hydrated_mineral_fraction': 'Hydrated Mineral Fraction',
                            'water_content': 'Bulk Water Abundance',
                            'water_liberation_yield': 'Water Liberation Yield',
                            'water_capture_efficiency': 'Water Vapor Capture Efficiency',
                            'water_processing_uptime': 'Water Processing Uptime',
                            'pgm_recovery_yield': 'PGM Recovery Yield',
                            'pgm_ppm': 'PGM Grade (Pt+Ir+Rh)',
                            'discount_rate': 'Discount Rate (real)',
                            'mining_rate': 'Mining Rate (kg/day)'
                        }
                        
                        if key in param_map:
                            df_param = param_map[key]
                            if df_param in df['Parameter'].values:
                                df.loc[df['Parameter'] == df_param, 'Value'] = value
                            else:
                                # Add new parameter
                                new_row = pd.DataFrame({'Parameter': [df_param], 'Value': [value]})
                                df = pd.concat([df, new_row], ignore_index=True)
                
                # Call enhanced function with destination parameter and Phase 3 features
                results = compute_economics_enhanced(
                    df, asteroid_name, t, a, e, i, cost_scenario,
                    target_market=target_market,
                    mission_number=1,
                    use_orbital_refinery=param_overrides.get('use_orbital_refinery', False) if enable_advanced else False,
                    total_expected_missions=param_overrides.get('expected_missions', 10) if enable_advanced else 10,
                    propulsion_architecture=propulsion_architecture,
                    water_to_propellant_fraction=param_overrides.get('water_to_propellant_fraction', 0.0) if enable_advanced else 0.0,
                    propellant_depot_type=('leo_depot' if param_overrides.get('depot_type') == 'LEO' else 'cislunar_depot'),
                    return_architecture=return_architecture,
                    capture_method=capture_method,
                    asteroid_diameter_m=capture_diameter_m,
                    lunar_water_price_case=param_overrides.get('lunar_water_price_case', 'base') if enable_advanced else 'base',
                    platinum_price_case=param_overrides.get('platinum_price_case', 'base') if enable_advanced else 'base',
                    pgm_absorption_case=param_overrides.get('pgm_absorption_case', 'half') if enable_advanced else 'half',
                    research_options=research_options
                )
                
                # Apply price multipliers if set
                if enable_advanced and param_overrides:
                    if 'pgm_price_multiplier' in param_overrides and results['Type'] != 'C':
                        multiplier = param_overrides['pgm_price_multiplier']
                        results['PGM_revenue'] *= multiplier
                        for metal in PGM_RATIOS:
                            results[f'{metal}_revenue'] *= multiplier
                        results['Gross_revenue'] = results['Water_revenue'] + results['PGM_revenue']
                        results['Net_profit'] = results['Gross_revenue'] - results['Total_cost']
                        sales_years = results.get('Sales_period_years', 1)
                        results['Discounted_revenue'] = discounted_terminal_revenue(
                            results['Gross_revenue'], results['Discount_rate'],
                            results['Total_mission_years'], sales_years)
                        results['NPV_net'] = results['Discounted_revenue'] - results['Total_cost']
                        results['ROI_pct'] = (results['Net_profit'] / results['Total_cost'] * 100) if results['Total_cost'] > 0 else 0
                        results['Profit_margin_pct'] = (results['Net_profit'] / results['Gross_revenue'] * 100) if results['Gross_revenue'] > 0 else 0

                if results:
                    refresh_financial_diagnostics(results)
                    # Store results and parameters in session state
                    st.session_state.pop('mission_ai_text', None)
                    st.session_state['analysis_results'] = results
                    st.session_state['analysis_input_df'] = df.copy()
                    st.session_state['analysis_complete'] = True
                    st.session_state['param_overrides'] = param_overrides if enable_advanced else {}
                    st.rerun()  # Refresh to show results
                    
            except Exception as e:
                st.error(f"Analysis failed: {str(e)}")
                import traceback
                st.code(traceback.format_exc())
    
    # Display results if they exist in session state
    if st.session_state.get('analysis_complete', False) and 'analysis_results' in st.session_state:
        results = st.session_state['analysis_results']
        param_overrides = st.session_state.get('param_overrides', {})
        st.caption(
            f"Active result: {LAUNCH_COST_PROFILES[results['Cost_scenario']]['label']} "
            f"(${results.get('Launch_cost_per_kg', LAUNCH_COST_PROFILES[results['Cost_scenario']]['launch_cost_per_kg']):,.0f}/kg benchmark)"
        )
        
        st.success(f"Analysis Complete: {results['Asteroid']} ({results['Type']}-type)")
        if results['Speculative_market']:
            st.warning(f"Speculative market scenario for {results['Market_label']}. {results['Delivery_limit']}")
        render_research_results(results)
        
        # Show parameter override indicator
        if param_overrides:
            st.info(f"This result uses {len(param_overrides)} saved advanced settings. "
                'They may include unchanged defaults. Open “Show advanced assumptions” to review them; '
                'run the analysis again after editing to update this result.')
        
        # Give the two long currency values enough width; retain native metrics.
        col1, col2 = st.columns(2)
        with col1:
            npv = results['NPV_net']
            st.metric("NET PRESENT VALUE", f"${npv:,.0f}")
        with col2:
            st.metric("RISK-ADJUSTED NPV", f"${results['Risk_adjusted_NPV']:,.0f}")
        col3, col4, col5 = st.columns(3)
        with col3:
            roi = ((results['Gross_revenue'] - results['Total_cost']) / results['Total_cost'] * 100)
            st.metric("RETURN ON INVESTMENT", f"{roi:.1f}%")
        with col4:
            st.metric("MISSION DURATION", f"{results['Total_mission_years']:.1f} years")
        with col5:
            st.metric("DELTA-V REQUIRED", f"{results['Delta_v_kms']:.1f} km/s",
                      help="Outbound flight plus the selected cargo route and logistics. The mining spacecraft has a separate propulsion budget.")

        st.caption(
            f"NPV bridge: ${results['Gross_revenue']:,.0f} gross revenue becomes "
            f"${results['Discounted_revenue']:,.0f} in present-value revenue after "
            f"{results['Total_mission_years']:.1f} mission years and the sales period; "
            f"${results['Discounted_revenue']:,.0f} − ${results['Total_cost']:,.0f} "
            f"= ${results['NPV_net']:,.0f}. ROI above is undiscounted accounting return."
        )
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### MISSION PROFILE")
            st.markdown(f"""
            **Type:** {results['Type']}-type asteroid  
            **Distance:** {results['Distance_AU']:.2f} AU  
            **Eccentricity:** {results['Eccentricity']:.3f}  
            **Inclination:** {results['Inclination_deg']:.1f}°  
            **Mining Spacecraft Wet/Dry Mass Ratio:** {results['Mass_ratio']:.2f}x  
            **Propulsion:** {results.get('Propulsion_label', 'Chemical')}  
            **Target market** · {results['Market_label']}\\
            **Return Architecture:** {results.get('Return_architecture_label', 'Not modeled')}  
            **Capture Method:** {results.get('Capture_method_label', 'Standard Landing & Mining')}  
            **Technical Success Scenario:** {results.get('Technical_success_probability', 0.65):.0%}  
            **Linearized Break-even Mass Ratio (BEMR proxy):** {results.get('BEMR', float('inf')):.2f}x  
            **Data Source:** {results['Data_source']}
            """)

            delta_status = results.get('Architecture_delta_v_status')
            delta_message = results.get('Architecture_delta_v_warning')
            if delta_status == 'outside_screen':
                st.warning(delta_message)
            elif delta_message:
                st.info(delta_message)
            
            st.markdown("#### TIMELINE")
            st.markdown(f"""
            **Outbound Transfer:** {results['Outbound_transfer_years']:.1f} years  
            **Mining Operations:** {results['Mining_duration_years']:.1f} years  
            **Return Transfer:** {results['Return_transfer_years']:.1f} years  
            **Logistics Delay:** {results.get('Logistics_delay_years', 0):.2f} years  
            **Qualification Delay:** {results.get('Qualification_delay_years', 0):.2f} years  
            **Total Duration:** {results['Total_mission_years']:.1f} years
            """)
            st.caption('Idealized transfer screening, not a launch-window or low-thrust trajectory solution. BEMR holds current unit economics fixed; it does not solve nonlinear market/cost break-even. First sales cash arrives at the end of the first sales year after mission completion.')
        
        with col2:
            st.markdown("#### ECONOMICS")
            
            # Show water destination for C-types
            if results['Type'] == 'C' and 'Water_destination' in results:
                st.markdown(f"**Water destination** · {results['Market_label']}")
                st.caption(
                    f"Competing supply considered: "
                    f"{results.get('Water_competing_supply_source', 'Earth-launched supply')}"
                )
                if results.get('Water_destination_override_reason'):
                    st.warning(results['Water_destination_override_reason'])
            
            st.markdown(f"""
            **LAUNCH & OPERATIONS**  
            Launch: ${results['Launch_cost']:,.0f}  
            Propellant: ${results['Propellant_cost']:,.0f}  
            Operations: ${results['Ops_cost']:,.0f}  
            Reentry: ${results['Reentry_cost']:,.0f}  
            
            **SPACECRAFT CAPEX (Phase 1)**  
            Spacecraft Bus: ${results.get('Spacecraft_bus_cost', 0):,.0f}  
            Mining Equipment: ${results.get('Mining_equipment_cost', 0):,.0f}  
            Processing Plant: ${results.get('Processing_plant_cost', 0):,.0f}  
            Development: ${results.get('Development_cost', 0):,.0f}  
            *Total CAPEX: ${results.get('Total_capex', 0):,.0f}*
            
            **TOTAL COST:** ${results['Total_cost']:,.0f}
            
            **REVENUE**  
            Water: ${results['Water_revenue']:,.0f}  
            PGMs: ${results['PGM_revenue']:,.0f}  
            **Gross:** ${results['Gross_revenue']:,.0f}
            
            **Market Impact:** {results['Market_impact']}
            """)

        st.markdown("#### PROPULSION & BULK RETURN")
        p1, p2, p3, p4 = st.columns(4)
        with p1:
            st.metric("Mining Craft Chemical Propellant", f"{results.get('Chemical_propellant_mass_kg', 0):,.0f} kg")
        with p2:
            st.metric("Mining Craft Electric Propellant", f"{results.get('Electric_propellant_mass_kg', 0):,.0f} kg")
        with p3:
            st.metric("Return Cargo", f"{results.get('Return_cargo_mass_kg', 0):,.0f} kg")
        with p4:
            st.metric("Return Transport Cost", f"${results.get('Return_transport_cost', 0):,.0f}")
        tug = results.get('Bulk_transport_details', {})
        st.caption(f"Cargo delivery requires {results['Return_delta_v_kms']:.2f} km/s. "
                   f"Separate cargo tug — outbound fuel: {tug.get('outbound_chemical_propellant_kg', 0) + tug.get('outbound_electric_propellant_kg', 0):,.0f} kg; return fuel: {results.get('Return_transport_propellant_kg', 0):,.0f} kg; Earth-launched support mass: {tug.get('earth_launch_mass_kg', 0):,.0f} kg. Asteroid cargo is NOT charged Earth launch cost.")
        if any(not v['power_time_feasible'] for v in results.get('Electric_power_time_screen', {}).values()):
            st.error('The selected cargo mass, electric power and transfer time are incompatible even under an ideal continuous-thrust check. See “Processing, logistics and financial diagnostics.” Economic outputs are conditional, not a feasible-mission forecast.')

        if not results.get('Return_transport_included', False):
            st.warning("Bulk return transportation is excluded. Select an advanced return architecture for a complete transport-cost screen.")

        if results['Type'] == 'C':
            st.markdown("#### WATER ALLOCATION")
            w1, w2, w3, w4 = st.columns(4)
            with w1:
                st.metric("Recovered Water", f"{results.get('Recoverable_water_kg', 0):,.0f} kg")
            with w2:
                st.metric("Water Offered for Sale", f"{results.get('Water_for_sale_kg', 0):,.0f} kg")
            with w3:
                st.metric("Water to Fuel", f"{results.get('Water_to_propellant_kg', 0):,.0f} kg")
            with w4:
                st.metric("Propellant Used", f"{results.get('Propellant_used_kg', 0):,.0f} kg")
            st.caption(
                f"Depot cost: ${results.get('Propellant_depot_cost', 0):,.0f} | "
                f"Avoided Earth supply: ${results.get('Avoided_earth_propellant_supply_cost', 0):,.0f} | "
                f"Surplus propellant not credited: {results.get('Propellant_surplus_kg', 0):,.0f} kg"
            )
            st.caption(
                f"Water process chain: {results.get('Bulk_water_abundance_pct', 0):.1f}% bulk water × "
                f"{results.get('Water_liberation_yield', 0):.0%} liberation × "
                f"{results.get('Water_vapor_capture_efficiency', 0):.0%} vapor capture × "
                f"{results.get('Water_processing_uptime', 0):.0%} uptime × "
                f"{results.get('Extraction_method_retention', 1):.3f} method retention = "
                f"{results.get('Water_effective_recovery_fraction', 0):.1%} effective recovery "
                "of contained water collected before extra stage/logistics losses and sale/fuel allocation. Bulk water abundance is not itself part of that recovery percentage."
            )
            st.caption(
                f"Hydrated minerals: {results.get('Hydrated_mineral_fraction_pct', 0):.0f}% of feed. "
                "This is reported separately and is not treated as water mass."
            )
        
        st.markdown("---")
        st.markdown("#### COMPREHENSIVE COST BREAKDOWN")
        
        # Enhanced pie chart with CAPEX categories
        labels = ['Launch', 'Propellant', 'Operations', 'Reentry', 
                 'Spacecraft Bus', 'Mining Equipment', 'Processing Plant', 
                 'Power/Propulsion', 'Development', 'Consumables']
        values = [
            results['Launch_cost'],
            results['Propellant_cost'],
            results['Ops_cost'],
            results['Reentry_cost'],
            results.get('Spacecraft_bus_cost', 0),
            results.get('Mining_equipment_cost', 0),
            results.get('Processing_plant_cost', 0),
            results.get('Power_systems_cost', 0) + results.get('Propulsion_systems_cost', 0),
            results.get('Development_cost', 0),
            results.get('Consumables_cost', 0)
        ]
        
        # Remove zero values
        labels_values = [(l, v) for l, v in zip(labels, values) if v > 0]
        if labels_values:
            labels, values = zip(*labels_values)
        
        fig = go.Figure(data=[go.Pie(
            labels=labels,
            values=values,
            hole=0.4,
            marker=dict(colors=['#58a6ff', '#388bfd', '#1f6feb', '#0969da', '#0550ae', '#033d8b', '#0a3069', '#002155', '#2ea043', '#238636'])
        )])
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#c9d1d9', family='Inter'),
            height=500,
            showlegend=True,
            legend=dict(font=dict(size=11))
        )
        st.plotly_chart(fig, width="stretch")
        
        # Cost comparison note
        st.info(f"Spacecraft capital costs: {money(results.get('Total_capex', 0))}. "
            'Includes the spacecraft bus, mining equipment, processing plant and other modeled hardware.')
        
        # BREAK-EVEN ANALYSIS SECTION
        st.markdown("---")
        st.markdown("### Mission assessment")
        st.markdown(mission_assessment(results))
        st.markdown("### 💡 BREAK-EVEN ANALYSIS")
        breakeven_data = analyze_breakeven(results, return_data=True)
        
        if results['NPV_net'] < 0:
            # Display key metrics
            col1, col2, col3 = st.columns(3)
            with col1:
                cost_reduction_needed = breakeven_data['scenarios']['cost_reduction']['reduction_needed_pct']
                st.metric("COST REDUCTION NEEDED", f"{cost_reduction_needed:.1f}%")
            with col2:
                revenue_increase_needed = breakeven_data['scenarios']['revenue_increase']['increase_needed_pct']
                st.metric("Revenue increase needed", f"{revenue_increase_needed:.1f}%" if np.isfinite(revenue_increase_needed) else 'Undefined from $0')
            with col3:
                breakeven_missions = breakeven_data['scenarios']['multi_mission'][0]['breakeven_missions']
                st.metric("Break-even at", f"{breakeven_missions:.1f} missions" if np.isfinite(breakeven_missions) else 'Not reached')
            if not breakeven_data['scenarios']['revenue_increase']['relative_increase_defined']:
                st.info(breakeven_data['scenarios']['revenue_increase']['explanation'] +
                    ' Required nominal sales under that schedule: ' + money(breakeven_data['scenarios']['revenue_increase']['target_revenue']) + '.')
            
            # Expandable detailed scenarios
            with st.expander("📊 DETAILED BREAK-EVEN SCENARIOS"):
                st.markdown("**Cost Reduction Path**")
                launch_path = breakeven_data['scenarios']['cost_reduction']
                st.markdown(f"""
                - **Reduction Needed:** {cost_reduction_needed:.1f}%
                - **NPV Break-even Total Cost:** ${launch_path['target_cost']:,.0f}
                - **Current Launch Cost:** ${launch_path['current_launch_cost_per_kg']:.0f}/kg
                """)
                if launch_path['launch_only_break_even_possible']:
                    st.markdown(
                        f"- **Maximum Break-even Launch Price:** "
                        f"${launch_path['required_launch_cost_per_kg']:,.0f}/kg"
                    )
                else:
                    st.warning(
                        "Launch savings alone cannot produce a non-negative NPV. "
                        f"Non-launch costs already exceed present-value revenue by "
                        f"${launch_path['non_launch_cost_gap']:,.0f}."
                    )
                
                if results['Earth_PGM_market'] and np.isfinite(revenue_increase_needed):
                    st.markdown("**Revenue Increase Path**")
                    st.markdown(f"""
                    - **Revenue Increase Needed:** {revenue_increase_needed:.1f}%
                    - **PGM Price Multiplier:** {breakeven_data['scenarios']['revenue_increase']['pgm_price_multiplier']:.2f}x
                    - **OR Extraction Increase:** {revenue_increase_needed:.1f}%
                    """)
                
                st.markdown("**Future Technology Path**")
                for era, data in breakeven_data['scenarios']['future_tech'].items():
                    status = "✅ PROFITABLE" if data['is_profitable'] else "❌ Still Unprofitable"
                    st.markdown(f"**{era}:** ${data['npv']:,.0f} - {status}")
        else:
            if results['Speculative_market'] or any(
                    not check['power_time_feasible'] for check in results['Electric_power_time_screen'].values()):
                st.info("NPV reaches break-even under the selected assumptions. Feasibility remains conditional.")
            else:
                st.success("✅ This mission is already profitable!")

        if ai_summary_available():
            if st.button("Generate AI strategic analysis", key="generate_mission_ai",
                         help="Sends this saved mission’s figures to OpenAI using the configured API key. API charges may apply."):
                with st.spinner("Generating analysis…"):
                    st.session_state['mission_ai_text'] = generate_breakeven_ai_summary(breakeven_data, results)
                if not st.session_state['mission_ai_text']:
                    st.warning("AI analysis could not be generated. Your mission assessment is still available.")
            if st.session_state.get('mission_ai_text'):
                st.markdown("#### AI strategic analysis")
                st.markdown(f'<div class="ai-analysis">{html.escape(st.session_state["mission_ai_text"])}</div>',
                            unsafe_allow_html=True)
        
        # MULTI-MISSION REUSABILITY SECTION
        st.markdown("---")
        st.markdown("### 🔄 MULTI-MISSION REUSABILITY ANALYSIS")
        
        st.markdown("""
        Spacecraft reusability can dramatically improve economics by amortizing launch costs 
        across multiple missions. Adjust parameters below to see the impact.
        """)
        
        col1, col2 = st.columns(2)
        with col1:
            num_missions = st.slider(
                "NUMBER OF MISSIONS", 1, 20, 5, 1, key="multi_missions",
                help="Number of repeated missions used to calculate cumulative cost and revenue. Each mission retains the selected single-mission resource and market assumptions."
            )
        with col2:
            reuse_fraction = st.slider(
                "REUSABLE SHARE OF ELIGIBLE CAPEX (%)", 0, 100, 70, 5, key="reuse_pct",
                help="Share of the model's reusable spacecraft capital value credited on missions after the first. This does not reduce consumables or mission-specific operating costs."
            ) / 100
        
        if st.button(
            "CALCULATE MULTI-MISSION ECONOMICS", width="stretch", key="multi_calc",
            help="Apply the selected fleet size and reusable-capital assumption to the current mission result."
        ):
            from asteroid_main_driver import compute_multi_mission_economics
            
            multi_results = compute_multi_mission_economics(results, num_missions, reuse_fraction)
            
            # Store multi-mission results in session state
            st.session_state['multi_mission_results'] = multi_results
            st.session_state['multi_mission_params'] = {
                'num_missions': num_missions,
                'reuse_fraction': reuse_fraction
            }
        
        # Display multi-mission results if they exist
        if 'multi_mission_results' in st.session_state and 'multi_mission_params' in st.session_state:
            multi_results = st.session_state['multi_mission_results']
            params = st.session_state['multi_mission_params']
            
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("TOTAL NPV", f"${multi_results['total_npv']:,.0f}")
            with col2:
                st.metric("AVG COST PER MISSION", f"${multi_results['avg_cost_per_mission']:,.0f}")
            with col3:
                breakeven_label = (
                    f"{multi_results['breakeven_missions']:.0f} missions"
                    if np.isfinite(multi_results['breakeven_missions']) else "Not reached"
                )
                st.metric("BREAKEVEN AT", breakeven_label)
            with col4:
                st.metric(
                    "SEQUENTIAL DURATION",
                    f"{multi_results['total_mission_duration_years']:.1f} years",
                    help="Elapsed program time if missions are flown one after another with no overlap."
                )
            st.caption(
                f"Each mission lasts {multi_results['single_mission_duration_years']:.1f} years. "
                "Multi-mission NPV discounts each mission's cost at its start and revenue after its completion."
            )
            
            # Multi-mission chart
            mission_numbers = list(range(1, params['num_missions'] + 1))
            cumulative_npvs = []
            
            cumulative_npvs = [
                row['cumulative_npv'] for row in multi_results['mission_breakdown']
            ]
            
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=mission_numbers,
                y=cumulative_npvs,
                mode='lines+markers',
                name='Cumulative NPV',
                line=dict(width=3, color='#58a6ff'),
                marker=dict(size=10),
                fill='tozeroy',
                fillcolor='rgba(168, 85, 247, 0.2)'
            ))
            
            fig.add_hline(y=0, line_dash="dash", line_color="#ffffff", opacity=0.5)
            
            fig.update_layout(
                title=f"Multi-Mission NPV Trajectory ({params['reuse_fraction']*100:.0f}% Reusability)",
                xaxis_title="Mission Number",
                yaxis_title="Cumulative NPV ($)",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#c9d1d9'),
                height=400
            )
            
            st.plotly_chart(fig, width="stretch")
            
            # Show individual mission breakdown
            with st.expander("📋 MISSION-BY-MISSION BREAKDOWN"):
                mission_breakdown = []
                for row in multi_results['mission_breakdown']:
                    mission_breakdown.append({
                        'Mission': row['mission'],
                        'Start Year': f"{row['start_year']:.1f}",
                        'Completion Year': f"{row['completion_year']:.1f}",
                        'Nominal Cost': f"${row['mission_cost']:,.0f}",
                        'PV Cost': f"${row['mission_cost_pv']:,.0f}",
                        'Nominal Revenue': f"${row['mission_revenue']:,.0f}",
                        'PV Revenue': f"${row['mission_revenue_pv']:,.0f}",
                        'Cumulative NPV': f"${row['cumulative_npv']:,.0f}"
                    })
                
                st.dataframe(pd.DataFrame(mission_breakdown), width="stretch")
        
        st.markdown("---")
        results_df = pd.DataFrame([results])
        csv = results_df.to_csv(index=False)
        st.download_button(
            label="DOWNLOAD RESULTS",
            data=csv,
            file_name=f"{results['Asteroid'].replace(' ', '_')}_analysis.csv",
            mime="text/csv"
        )


# ============================================================================
# TAB 2: ECONOMIC ANALYSIS (NEW - Phase 1)
# ============================================================================
with tab2:
    st.markdown("### RESULT DETAILS")
    with st.expander("How to use this page"):
        st.markdown("""
        This page explains the most recent Mission result. Use it to determine *why* NPV changed:
        inspect cost shares, market saturation, price effects, refinery economics, and technology comparisons.
        Controls here are diagnostic comparisons and do not silently rewrite the saved Mission result.
        """)
    
    if not st.session_state.get('analysis_complete', False):
        st.info("Run an analysis in the MISSION tab first to see its detailed breakdown.")
    else:
        results = st.session_state['analysis_results']
        
        st.success(f"Analyzing: **{results['Asteroid']}** ({results['Type']}-type)")
        if results['Speculative_market']:
            st.warning(f"Speculative market scenario for {results['Market_label']}. {results['Delivery_limit']}")
        
        # ===== COST ANALYSIS =====
        st.markdown("### 💰 COMPREHENSIVE COST ANALYSIS")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Launch & Operations")
            launch_ops_costs = {
                'Launch': results['Launch_cost'],
                'Propellant': results['Propellant_cost'],
                'Operations': results['Ops_cost'],
                'Reentry': results['Reentry_cost']
            }
            
            for item, cost in launch_ops_costs.items():
                pct = (cost / results['Total_cost']) * 100
                st.metric(item, f"${cost:,.0f}", f"{pct:.1f}% of total")
            
            total_launch_ops = sum(launch_ops_costs.values())
            st.markdown(f"**Subtotal:** ${total_launch_ops:,.0f}")
        
        with col2:
            st.markdown("#### Spacecraft Capital Expenditure")
            capex_costs = {
                'Spacecraft Bus': results.get('Spacecraft_bus_cost', 0),
                'Mining Equipment': results.get('Mining_equipment_cost', 0),
                'Processing Plant': results.get('Processing_plant_cost', 0),
                'Power/Propulsion': results.get('Power_systems_cost', 0) + results.get('Propulsion_systems_cost', 0),
                'Development': results.get('Development_cost', 0),
                'Consumables': results.get('Consumables_cost', 0)
            }
            
            for item, cost in capex_costs.items():
                if cost > 0:
                    pct = (cost / results['Total_cost']) * 100
                    st.metric(item, f"${cost:,.0f}", f"{pct:.1f}% of total")
            
            st.markdown(f"**Total CAPEX:** ${results.get('Total_capex', 0):,.0f}")
            if results.get('Reusable_capex_value', 0) > 0:
                st.caption(f"Reusable Value: ${results['Reusable_capex_value']:,.0f} (for mission 2+)")
        
        # Cost comparison chart
        st.markdown("---")
        st.markdown("#### Cost Category Comparison")
        
        fig = go.Figure()
        
        categories = ['Launch/Ops', 'Spacecraft CAPEX']
        costs = [total_launch_ops, results.get('Total_capex', 0)]
        
        fig.add_trace(go.Bar(
            x=categories,
            y=costs,
            marker_color=['#7c3aed', '#1f6feb'],
            text=[f"${c:,.0f}" for c in costs],
            textposition='auto'
        ))
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#c9d1d9'),
            yaxis_title="Cost ($)",
            height=400,
            showlegend=False
        )
        
        st.plotly_chart(fig, width="stretch")
        
        st.info(f"""
        💡 **Key Insight:** Spacecraft hardware represents {(results.get('Total_capex', 0)/results['Total_cost']*100):.1f}% 
        of total mission cost. This is often the dominant expense in asteroid mining missions.
        """)
        
        # ===== REVENUE ANALYSIS =====
        st.markdown("---")
        st.markdown("### 💎 REVENUE ANALYSIS")
        
        if results['Type'] == 'C':
            # C-type water analysis
            st.markdown("#### Water Economics (C-Type Asteroid)")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Water Recovered", f"{results['Recoverable_water_kg']:,.0f} kg")
            with col2:
                st.metric("Price per kg", f"${results.get('Water_price_per_kg', 0):,.0f}")
            with col3:
                st.metric("Total Revenue", f"${results['Water_revenue']:,.0f}")
            
            if 'Water_destination' in results:
                st.markdown(f"**Destination** · {results['Market_label']}")
                
                dest_info = WATER_MARKET_BY_DESTINATION[results['Water_destination']]
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f"""
                    **Market Details:**
                    - Annual Capacity: {dest_info['annual_market_capacity_kg']:,} kg/year
                    - Competition adjustment: {'Included in price case' if results['Water_destination'] == 'Lunar_Surface' else format(dest_info['competition_factor'], '.0%')}
                    - Base Price: ${results['Water_base_price_per_kg']:,}/kg
                    """)
                
                with col2:
                    if 'Water_market_share' in results:
                        market_share = results['Water_market_share']
                        st.markdown(f"""
                        **Market Impact:**
                        - Market Share: {market_share:.1%}
                        - Delivery Advantage: {results.get('Water_delivery_advantage', 0):.1f} km/s
                        - Status: {results['Market_impact']}
                        """)
                
                # Destination comparison
                st.markdown("#### Hypothetical destination-price comparison")
                st.caption('Price-only illustration: these destinations require different delivery legs. '
                    'The values below do not include those transport costs and do not change the saved mission result.')
                
                comparison_data = []
                for dest_name, dest_label in MARKET_LABELS.items():
                    quote = calculate_water_revenue_by_destination(
                        results['Water_for_sale_kg'], results['Delta_v_kms'], dest_name,
                        results['Sales_period_years'], lunar_price_case=results['Lunar_water_price_case'])
                    est_price = quote['adjusted_price_per_kg'] * param_overrides.get('water_price_multiplier', 1.0)
                    est_revenue = results['Water_for_sale_kg'] * est_price
                    comparison_data.append({
                        'Destination': dest_label,
                        'Price/kg': f"${est_price:,.0f}",
                        'Est. Revenue': f"${est_revenue:,.0f}",
                            'vs Current': (f"{(est_revenue/results['Water_revenue']-1)*100:+.0f}%"
                                if results['Water_revenue'] else 'Not defined from zero revenue')
                    })
                
                st.dataframe(pd.DataFrame(comparison_data), width="stretch")
        
        elif not results['Earth_PGM_market']:
            st.markdown(f"#### Platinum-group metals · {results['Market_label']}")
            st.caption(results['Market_impact'])
            cols = st.columns(3)
            with cols[0]:
                st.metric("Recovered metals", f"{results['Recoverable_PGM_kg']:,.2f} kg")
            with cols[1]:
                st.metric("Metals sold", f"{results['PGM_sold_kg']:,.2f} kg")
            with cols[2]:
                st.metric("Total revenue", money(results['PGM_revenue']))
            st.dataframe(pd.DataFrame([{
                'Metal': m, 'Recovered (kg)': f"{results[m + '_kg']:,.3f}",
                'Share of contract revenue': money(results[m + '_revenue'])
            } for m in PGM_RATIOS]), hide_index=True)
        else:
            # M/S/X-type PGM analysis
            st.markdown("#### PGM Economics (Earth market)")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total PGMs", f"{results['Recoverable_PGM_kg']:.2f} kg")
            with col2:
                avg_price = results['PGM_revenue'] / (results['Recoverable_PGM_kg'] * 32.15) if results['Recoverable_PGM_kg'] > 0 else 0
                st.metric("Avg Price", f"${avg_price:,.0f}/oz")
            with col3:
                st.metric("Total Revenue", f"${results['PGM_revenue']:,.0f}")
            
            # Individual PGM breakdown
            st.markdown("#### PGM Breakdown by Metal")
            
            pgm_data = []
            for metal in ['Pt', 'Pd', 'Rh', 'Ir', 'Os', 'Ru']:
                if f'{metal}_kg' in results:
                    market_share = results.get(f'{metal}_market_share_pct', 0)
                    price_impact = results.get(f'{metal}_price_impact_pct', 0)
                    
                    # Warning level
                    if market_share > 50:
                        warning = "🔴 CRITICAL"
                    elif market_share > 25:
                        warning = "🟡 WARNING"
                    elif market_share > 10:
                        warning = "🟠 CAUTION"
                    else:
                        warning = "🟢 OK"
                    
                    pgm_data.append({
                        'Metal': metal,
                        'Mass (kg)': f"{results[f'{metal}_kg']:.3f}",
                        'Revenue': f"${results[f'{metal}_revenue']:,.0f}",
                        'Market Share': f"{market_share:.2f}%",
                        'Price Impact': f"{price_impact:+.1f}%",
                        'Status': warning
                    })
            
            if pgm_data:
                st.dataframe(pd.DataFrame(pgm_data), width="stretch", hide_index=True)
                
                st.warning(f"⚠️ **Market Impact:** {results['Market_impact']}")
                
                # ===== MULTI-YEAR PRICING TIMELINE =====
                st.markdown("---")
                st.markdown("#### 📅 Multi-Year Price Recovery Timeline")
                
                st.info("""
                **Dynamic Pricing Model:** Prices recover over time as markets adjust to new supply.
                - Year 1: Full price impact
                - Years 2-3: 70% impact (partial recovery)
                - Years 4-5: 40% impact (significant recovery)
                - Years 6+: 20% impact (new equilibrium)
                """)
                
                # Show year-by-year pricing for a selected metal
                metal_selector = st.selectbox(
                    "Select metal to see year-by-year pricing:",
                    ['Pt', 'Pd', 'Rh', 'Ir', 'Os', 'Ru'],
                    key='metal_timeline',
                    help="Choose the platinum-group metal whose modeled price path you want to inspect. This changes the diagnostic chart only, not the mission result."
                )
                
                # Get year-by-year data from backend
                # We need to recalculate with the detailed breakdown
                from asteroid_main_driver import PGM_RATIOS, PGM_PRICES, calculate_pgm_revenue_with_market_impact
                
                pgm_kg = results['Recoverable_PGM_kg']
                mission_years = int(np.ceil(results['Sales_period_years']))
                
                pgm_breakdown_full, _ = calculate_pgm_revenue_with_market_impact(
                    pgm_kg, mission_years,
                    platinum_price_case=results.get('Platinum_price_case', 'base'),
                    absorption_case=results.get('PGM_absorption_case', 'half'),
                    element_masses={m: results.get(f'{m}_kg', 0) for m in PGM_RATIOS})
                
                if metal_selector in pgm_breakdown_full and 'year_by_year' in pgm_breakdown_full[metal_selector]:
                    year_data = pgm_breakdown_full[metal_selector]['year_by_year']
                    
                    # Create timeline chart
                    years = [y['year'] for y in year_data]
                    prices = [y['price_per_oz'] for y in year_data]
                    base_price = PGM_PRICES[metal_selector]
                    
                    fig = go.Figure()
                    
                    # Actual price line
                    fig.add_trace(go.Scatter(
                        x=years,
                        y=prices,
                        mode='lines+markers',
                        name='Actual Price',
                        line=dict(width=3, color='#58a6ff'),
                        marker=dict(size=10)
                    ))
                    
                    # Base price line
                    fig.add_trace(go.Scatter(
                        x=years,
                        y=[base_price] * len(years),
                        mode='lines',
                        name='Base Price (no asteroid)',
                        line=dict(width=2, color='#22c55e', dash='dash')
                    ))
                    
                    fig.update_layout(
                        title=f"{metal_selector} Price Recovery Over Time",
                        xaxis_title="Year",
                        yaxis_title="Price ($/oz)",
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#c9d1d9'),
                        height=400,
                        showlegend=True,
                        legend=dict(bgcolor='rgba(20, 5, 40, 0.8)')
                    )
                    
                    st.plotly_chart(fig, width="stretch")
                    
                    # Show data table
                    with st.expander("📊 Detailed Year-by-Year Data"):
                        year_df = pd.DataFrame([{
                            'Year': y['year'],
                            'Price/oz': f"${y['price_per_oz']:,.0f}",
                            'Price Change': f"{y['price_change_pct']:+.2f}%",
                            'kg Sold': f"{y['kg_sold']:.3f}",
                            'Revenue': f"${y['revenue']:,.0f}"
                        } for y in year_data])
                        st.dataframe(year_df, width="stretch", hide_index=True)
                
                # ===== MULTI-MISSION MARKET SCENARIOS =====
                st.markdown("---")
                st.markdown("#### 🔄 Multi-Mission Market Flooding Scenarios")
                
                st.warning("""
                **What if you mine multiple asteroids like this one?**  
                As you flood the market with more missions, prices drop further. This models cumulative market impact.
                """)
                
                num_missions_market = st.slider(
                    "Number of identical missions to this asteroid:",
                    min_value=1,
                    max_value=20,
                    value=5,
                    key='multi_mission_market',
                    help="Number of identical resource deliveries used to estimate cumulative market flooding and the resulting decline in revenue per mission."
                )
                
                if num_missions_market > 1 and results['PGM_revenue'] < 0.5:
                    st.caption("Revenue rounds to zero. A percentage change from that baseline is undefined.")
                elif num_missions_market > 1:
                    # Calculate market impact for multiple missions
                    cumulative_scenarios = []
                    
                    for n_missions in range(1, num_missions_market + 1):
                        # Total PGMs from n missions
                        total_pgm_multi = pgm_kg * n_missions
                        
                        # Recalculate with higher supply
                        pgm_multi_breakdown, total_rev_multi = calculate_pgm_revenue_with_market_impact(
                            total_pgm_multi, mission_years,
                            platinum_price_case=results.get('Platinum_price_case', 'base'),
                            absorption_case=results.get('PGM_absorption_case', 'half'),
                            element_masses={m: results.get(f'{m}_kg', 0) * n_missions for m in PGM_RATIOS}
                        )
                        
                        # Get average price impact
                        avg_impact = sum([pgm_multi_breakdown[m]['price_impact_pct'] for m in PGM_RATIOS.keys()]) / len(PGM_RATIOS)
                        
                        # Get worst metal (most impacted)
                        worst_metal = max(pgm_multi_breakdown.keys(), 
                                        key=lambda m: abs(pgm_multi_breakdown[m]['price_impact_pct']))
                        worst_impact = pgm_multi_breakdown[worst_metal]['price_impact_pct']
                        worst_share = (pgm_multi_breakdown[worst_metal]['annual_kg'] / 
                                     PGM_ANNUAL_PRODUCTION[worst_metal]) * 100
                        
                        cumulative_scenarios.append({
                            'Missions': n_missions,
                            'Total PGM (kg)': f"{total_pgm_multi:.2f}",
                            'Total Revenue': f"${total_rev_multi:,.0f}",
                            'Avg Price Impact': f"{avg_impact:+.1f}%",
                            'Worst Metal': worst_metal,
                            'Worst Impact': f"{worst_impact:+.1f}%",
                            'Worst Market Share': f"{worst_share:.2f}%"
                        })
                    
                    st.dataframe(pd.DataFrame(cumulative_scenarios), width="stretch", hide_index=True)
                    
                    # Visual chart of revenue degradation
                    fig = go.Figure()
                    
                    missions = [s['Missions'] for s in cumulative_scenarios]
                    revenues = [float(s['Total Revenue'].replace('$', '').replace(',', '')) for s in cumulative_scenarios]
                    
                    # Revenue per mission (shows degradation)
                    rev_per_mission = [r/m for r, m in zip(revenues, missions)]
                    
                    fig.add_trace(go.Scatter(
                        x=missions,
                        y=rev_per_mission,
                        mode='lines+markers',
                        name='Revenue per Mission',
                        line=dict(width=3, color='#1f6feb'),
                        marker=dict(size=10),
                        fill='tozeroy',
                        fillcolor='rgba(236, 72, 153, 0.2)'
                    ))
                    
                    fig.update_layout(
                        title="Revenue Degradation from Market Flooding",
                        xaxis_title="Number of Missions",
                        yaxis_title="Revenue per Mission ($)",
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#c9d1d9'),
                        height=400
                    )
                    
                    st.plotly_chart(fig, width="stretch")
                    
                    st.error(f"""
                    ⚠️ **Market Saturation Warning:** 
                    - After {num_missions_market} missions, revenue per mission drops to ${rev_per_mission[-1]:,.0f}
                    - This is {(1 - rev_per_mission[-1]/rev_per_mission[0])*100:.1f}% lower than first mission
                    - {worst_metal} becomes {worst_share:.1f}% of global annual production
                    """)
                
                # ===== EXTERNAL MARKET SHOCK SCENARIOS =====
                st.markdown("---")
                st.markdown("#### 💥 External Market Shock Scenarios")
                
                st.info("""
                **What if PGM markets change dramatically?**  
                Model various scenarios: new industrial demand, competing supply, technological substitution.
                """)
                
                shock_scenario = st.selectbox(
                    "Select market scenario:",
                    [
                        "Baseline (current prices)",
                        "EV Boom (+50% Pd demand, +30% Pt demand)",
                        "Hydrogen Economy (+100% Pt demand)",
                        "Catalyst Substitution (-30% all PGM demand)",
                        "New Mine Discovery (-20% prices)",
                        "Supply Chain Crisis (+40% prices)"
                    ],
                    key='shock_scenario',
                    help="Apply a transparent demand or price multiplier to the metal-by-metal revenue breakdown. These are stress tests, not forecasts."
                )
                
                # Apply scenario multipliers
                scenario_multipliers = {
                    "Baseline (current prices)": {'Pt': 1.0, 'Pd': 1.0, 'Rh': 1.0, 'Ir': 1.0, 'Os': 1.0, 'Ru': 1.0},
                    "EV Boom (+50% Pd demand, +30% Pt demand)": {'Pt': 1.3, 'Pd': 1.5, 'Rh': 1.1, 'Ir': 1.0, 'Os': 1.0, 'Ru': 1.0},
                    "Hydrogen Economy (+100% Pt demand)": {'Pt': 2.0, 'Pd': 1.2, 'Rh': 1.0, 'Ir': 1.3, 'Os': 1.0, 'Ru': 1.5},
                    "Catalyst Substitution (-30% all PGM demand)": {'Pt': 0.7, 'Pd': 0.7, 'Rh': 0.7, 'Ir': 0.7, 'Os': 0.7, 'Ru': 0.7},
                    "New Mine Discovery (-20% prices)": {'Pt': 0.8, 'Pd': 0.8, 'Rh': 0.8, 'Ir': 0.8, 'Os': 0.8, 'Ru': 0.8},
                    "Supply Chain Crisis (+40% prices)": {'Pt': 1.4, 'Pd': 1.4, 'Rh': 1.4, 'Ir': 1.4, 'Os': 1.4, 'Ru': 1.4}
                }
                
                multipliers = scenario_multipliers[shock_scenario]
                
                # Calculate new revenues
                shock_comparison = []
                for metal in ['Pt', 'Pd', 'Rh', 'Ir', 'Os', 'Ru']:
                    if f'{metal}_revenue' in results:
                        base_revenue = results[f'{metal}_revenue']
                        shock_revenue = base_revenue * multipliers[metal]
                        change_pct = (multipliers[metal] - 1) * 100
                        
                        shock_comparison.append({
                            'Metal': metal,
                            'Base Revenue': f"${base_revenue:,.0f}",
                            'Scenario Revenue': f"${shock_revenue:,.0f}",
                            'Change': f"{change_pct:+.0f}%",
                            'Price Multiplier': f"{multipliers[metal]:.1f}x"
                        })
                
                if shock_comparison:
                    st.dataframe(pd.DataFrame(shock_comparison), width="stretch", hide_index=True)
                    
                    base_total = results['PGM_revenue']
                    shock_total = sum([float(s['Scenario Revenue'].replace('$', '').replace(',', '')) 
                                      for s in shock_comparison])
                    
                    st.metric(
                        "Total PGM Revenue in Scenario",
                        f"${shock_total:,.0f}",
                        f"{((shock_total/base_total - 1)*100):+.1f}% vs baseline" if base_total else 'No baseline revenue'
                    )
        
        # ===== PROFITABILITY METRICS =====
        st.markdown("---")
        st.markdown("### 📈 PROFITABILITY METRICS")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Net Profit", f"${results['Net_profit']:,.0f}")
        with col2:
            st.metric("NPV", f"${results['NPV_net']:,.0f}")
        with col3:
            roi_color = "normal" if results.get('ROI_pct', 0) > 0 else "inverse"
            st.metric("ROI", f"{results.get('ROI_pct', 0):.1f}%", delta_color=roi_color)
        with col4:
            margin_color = "normal" if results.get('Profit_margin_pct', 0) > 0 else "inverse"
            st.metric("Profit Margin", f"{results.get('Profit_margin_pct', 0):.1f}%", delta_color=margin_color)
        
        # NPV bridge waterfall chart
        st.markdown("#### Gross Revenue to NPV Bridge")
        discounting_loss = results['Discounted_revenue'] - results['Gross_revenue']
        
        fig = go.Figure(go.Waterfall(
            name = "Cash Flow",
            orientation = "v",
            measure = ["absolute", "relative", "total", "relative", "total"],
            x = ["Gross Revenue", "Time-Value Adjustment", "PV Revenue", "Costs", "NPV"],
            y = [results['Gross_revenue'], discounting_loss,
                 results['Discounted_revenue'], -results['Total_cost'], results['NPV_net']],
            connector = {"line":{"color":"rgb(168, 85, 247)"}},
            decreasing = {"marker":{"color":"#ef4444"}},
            increasing = {"marker":{"color":"#22c55e"}},
            totals = {"marker":{"color":"#3b82f6"}}
        ))
        
        fig.update_layout(
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='#c9d1d9'),
            height=400
        )
        
        st.plotly_chart(fig, width="stretch")
        st.caption(
            "The time-value adjustment discounts sales that occur after mission completion. "
            "This bridge uses the same cash-flow convention as the headline NPV."
        )
        
        # ===== ORBITAL REFINERY ANALYSIS (Phase 3) =====
        st.markdown("---")
        st.markdown("### 🏭 ORBITAL REFINERY ANALYSIS (Phase 3)")
        
        if results.get('Use_orbital_refinery', False):
            st.success("✅ **Orbital Refinery ENABLED for this analysis**")
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Return Mass", f"{results['Refinery_return_mass_kg']:,.0f} kg")
            with col2:
                st.metric("Mass Reduction", f"{results['Refinery_mass_reduction']:.1f}x")
            with col3:
                st.metric("Refinery Cost", f"${results['Refinery_capex_amortized'] + results['Refinery_operations_cost']:,.0f}")
        else:
            st.info("ℹ️ **Orbital Refinery NOT enabled** - Using standard Earth return")
            
            # Show comparison: What if we used orbital refinery?
            st.markdown("#### 💡 What if you used an Orbital Refinery?")
            
            from asteroid_main_driver import compare_refinery_scenarios
            
            # Get refinery comparison
            comparison = compare_refinery_scenarios(
                results['Regolith_mass_kg'],
                results['Recoverable_PGM_kg'],
                results['Recoverable_water_kg'],
                total_expected_missions=10
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("##### Without Refinery (Current)")
                st.markdown(f"""
                - **Return Mass:** {comparison['without_refinery']['return_mass_kg']:,.0f} kg
                - **Reentry Cost:** ${comparison['without_refinery']['reentry_cost']:,.0f}
                - **Processing:** ${comparison['without_refinery']['processing_cost']:,.0f}
                - **Total:** ${comparison['without_refinery']['reentry_cost'] + comparison['without_refinery']['processing_cost']:,.0f}
                """)
            
            with col2:
                st.markdown("##### With Orbital Refinery")
                st.markdown(f"""
                - **Return Mass:** {comparison['with_refinery']['return_mass_kg']:,.0f} kg ({comparison['with_refinery']['mass_reduction_factor']:.0f}x reduction!)
                - **Reentry Cost:** ${comparison['with_refinery']['reentry_cost']:,.0f}
                - **Refinery Cost:** ${comparison['with_refinery']['total_refinery_costs']:,.0f}
                - **Total:** ${comparison['with_refinery']['reentry_cost'] + comparison['with_refinery']['total_refinery_costs']:,.0f}
                """)
            
            # Comparison metrics
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Savings/Mission", f"${comparison['cost_savings_per_mission']:,.0f}")
            with col2:
                st.metric("Total Savings (10 missions)", f"${comparison['total_savings']:,.0f}")
            with col3:
                st.metric("Break-even Missions", f"{comparison['breakeven_missions']:.1f}")
            with col4:
                roi_color = "normal" if comparison['roi_percent'] > 0 else "inverse"
                st.metric("ROI", f"{comparison['roi_percent']:.0f}%", delta_color=roi_color)
            
            # Recommendation
            if comparison['recommendation'] == 'BUILD REFINERY':
                st.success(f"""
                ✅ **RECOMMENDATION: BUILD ORBITAL REFINERY**
                - Break-even at {comparison['breakeven_missions']:.1f} missions
                - ROI of {comparison['roi_percent']:.0f}% over 10 missions
                - Saves ${comparison['total_savings']:,.0f} total
                """)
            else:
                st.warning(f"""
                ⚠️ **RECOMMENDATION: SKIP REFINERY**
                - Break-even requires {comparison['breakeven_missions']:.0f} missions
                - Not economical for planned mission count
                - Consider if planning {comparison['breakeven_missions']:.0f}+ missions
                """)
            
            # Enable refinery chart
            st.markdown("#### Cost Comparison Over Multiple Missions")
            
            missions = list(range(1, 21))
            costs_without = []
            costs_with = []
            
            single_cost_without = comparison['without_refinery']['reentry_cost'] + comparison['without_refinery']['processing_cost']
            single_cost_with = comparison['with_refinery']['reentry_cost'] + comparison['with_refinery']['total_refinery_costs']
            refinery_capex = comparison['refinery_investment']
            
            cumulative_without = 0
            cumulative_with = refinery_capex  # Upfront investment
            
            for m in missions:
                cumulative_without += single_cost_without
                if m == 1:
                    cumulative_with += single_cost_with
                else:
                    # Subsequent missions don't pay capex again
                    cumulative_with += (single_cost_with - comparison['with_refinery']['refinery_capex_amortized'])
                
                costs_without.append(cumulative_without)
                costs_with.append(cumulative_with)
            
            fig = go.Figure()
            
            fig.add_trace(go.Scatter(
                x=missions,
                y=costs_without,
                mode='lines+markers',
                name='Without Refinery',
                line=dict(width=3, color='#ef4444')
            ))
            
            fig.add_trace(go.Scatter(
                x=missions,
                y=costs_with,
                mode='lines+markers',
                name='With Refinery',
                line=dict(width=3, color='#22c55e')
            ))
            
            # Add breakeven line
            if comparison['breakeven_missions'] <= 20:
                fig.add_vline(
                    x=comparison['breakeven_missions'],
                    line_dash="dash",
                    line_color="#58a6ff",
                    annotation_text=f"Break-even: {comparison['breakeven_missions']:.1f} missions"
                )
            
            fig.update_layout(
                title="Cumulative Costs: With vs Without Orbital Refinery",
                xaxis_title="Mission Number",
                yaxis_title="Cumulative Cost ($)",
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#c9d1d9'),
                height=400,
                showlegend=True,
                legend=dict(bgcolor='rgba(20, 5, 40, 0.8)')
            )
            
            st.plotly_chart(fig, width="stretch")
        
        # ===== CAPTURE TECHNOLOGY COMPARISON (Phase 3.2) =====
        st.markdown("---")
        st.markdown("### ILLUSTRATIVE CAPTURE-TECHNOLOGY COMPARISON")
        
        from asteroid_main_driver import compare_capture_methods, CAPTURE_TECHNOLOGIES
        
        # Get capture comparison
        capture_comp = compare_capture_methods(
            mission_duration_years=results['Total_mission_years'],
            propellant_cost=results['Propellant_cost'],
            asteroid_diameter_m=capture_diameter_m or 50,
            mining_duration_years=results['Mining_duration_years']
        )
        
        st.warning(
            "Method coefficients are explicit scenario assumptions, not demonstrated flight performance. "
            "The method selected on the Mission page is included in mission mass, duration, recovered product, "
            "CAPEX, return propellant, and risk-adjusted NPV; this table compares all alternatives."
        )
        
        # Create comparison table
        method_data = []
        for method_key, method_info in capture_comp['all_methods'].items():
            cost = method_info.get('total_cost', 0)
            duration = method_info['mission_duration_years']
            risk = method_info.get('risk_multiplier', 1.0)
            applicable = method_info.get('applicable', True)
            
            status = "✅" if applicable else "❌"
            
            method_data.append({
                'Method': CAPTURE_TECHNOLOGIES[method_key]['name'],
                'Status': 'Within modeled range' if applicable else 'Outside modeled range',
                'Duration': f"{duration:.1f} years",
                'Risk Factor': f"{risk:.1f}x",
                'Success Scenario': f"{method_info.get('technical_success_probability', 0):.0%}",
                'Throughput': f"{method_info.get('throughput_multiplier', 1):.2f}x",
                'Recovery': f"{method_info.get('recovery_multiplier', 1):.2f}x",
                'Product Retained': f"{method_info.get('product_retention', 1):.0%}",
                'Additional Cost': f"${cost:,.0f}" if cost != 0 else "$0",
                'Notes': method_info['notes']
            })
        
        st.dataframe(pd.DataFrame(method_data), width="stretch", hide_index=True)
        
        # Highlight recommendations
        col1, col2, col3 = st.columns(3)
        with col1:
            cheapest_method, cheapest_data = capture_comp['cheapest']
            st.metric("💰 Cheapest", CAPTURE_TECHNOLOGIES[cheapest_method]['name'])
        with col2:
            fastest_method, fastest_data = capture_comp['fastest']
            st.metric("⚡ Fastest", CAPTURE_TECHNOLOGIES[fastest_method]['name'],
                     f"{fastest_data['mission_duration_years']:.1f} years")
        with col3:
            safest_method, safest_data = capture_comp['lowest_risk']
            st.metric("🛡️ Lowest Risk", CAPTURE_TECHNOLOGIES[safest_method]['name'],
                     f"{safest_data['risk_multiplier']:.1f}x")
        
        # Detailed view
        with st.expander("📋 Detailed Method Comparison"):
            for method_key, method_info in capture_comp['all_methods'].items():
                st.markdown(f"**{CAPTURE_TECHNOLOGIES[method_key]['name']}**")
                
                if method_key == 'standard':
                    st.caption("Traditional landing and mining approach (baseline)")
                else:
                    benefits = CAPTURE_TECHNOLOGIES[method_key].get('benefits', [])
                    if benefits:
                        st.markdown("Benefits:")
                        for benefit in benefits:
                            st.markdown(f"- {benefit}")
                    
                    if 'size_requirement' in method_info:
                        st.caption(f"Requirement: {method_info['size_requirement']}")
                    
                    if method_info.get('total_cost', 0) > 0:
                        st.caption(f"Additional investment: ${method_info['total_cost']:,.0f}")
                
                st.markdown("---")
        
        # ===== PROPELLANT DEPOT ANALYSIS (Phase 3.3) =====
        if results['Type'] == 'C':
            st.markdown("---")
            st.markdown("### 🛢️ PROPELLANT DEPOT ANALYSIS (Phase 3.3)")
            
            st.info("**C-type asteroids can provide water for propellant!** Convert H2O → H2 + O2 for rocket fuel")
            
            # Compare propellant strategies
            prop_comp = compare_propellant_strategies(
                water_kg=results['Recoverable_water_kg'],
                earth_delivery_cost_per_kg=LAUNCH_COST_PROFILES[cost_scenario]['launch_cost_per_kg'],
                total_missions=10
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🌍 Launch from Earth (Standard)")
                earth_strat = prop_comp['earth_launch']
                st.markdown(f"""
                - **Cost per mission:** ${earth_strat['cost_per_mission']:,.0f}
                - **Total cost (10 missions):** ${earth_strat['total_cost']:,.0f}
                - **CAPEX:** ${earth_strat['capex']:,.0f}
                - **Flexibility:** {earth_strat['flexibility']}
                """)
            
            with col2:
                st.markdown("#### 🛰️ Cislunar Depot")
                depot_strat = prop_comp['cislunar_depot']
                st.markdown(f"""
                - **Cost per mission:** ${depot_strat['cost_per_mission']:,.0f}
                - **Total cost (10 missions):** ${depot_strat['total_cost']:,.0f}
                - **CAPEX:** ${depot_strat['capex']:,.0f}
                - **Savings:** ${depot_strat.get('savings_vs_earth', 0):,.0f}
                """)
            
            # Recommendation
            if prop_comp['recommendation'] == 'Cislunar Depot':
                st.success(f"""
                ✅ **RECOMMENDATION: {prop_comp['recommendation']}**  
                {prop_comp['rationale']}
                """)
            else:
                st.warning(f"""
                ⚠️ **RECOMMENDATION: {prop_comp['recommendation']}**  
                {prop_comp['rationale']}
                """)
            
            # Propellant conversion details
            with st.expander("⚗️ Propellant Conversion Details"):
                st.markdown(f"""
                **Water Electrolysis Process:**
                - Input: {prop_comp['water_available_kg']:,.0f} kg H2O from asteroid
                - Output: ~{prop_comp['water_available_kg'] * 0.89:,.0f} kg propellant (H2 + O2)
                - Conversion efficiency: 89%
                - Process: Water → Electrolysis → Hydrogen + Oxygen
                - Storage: Cryogenic tanks at depot
                - Usage: Refuel missions en route to/from asteroids
                
                **Cost Breakdown:**
                - Depot infrastructure: $400M (amortized over missions)
                - Electrolysis operations: ~$50k/day processing
                - Storage: Cryogenic systems included
                - Distribution: Rendezvous with passing spacecraft
                """)
        
        # ===== SCENARIO COMPARISON =====
        st.markdown("---")
        st.markdown("### 🚀 COST SCENARIO SENSITIVITY")
        
        st.markdown("How would this mission perform under different cost scenarios?")
        
        # Quick comparison
        scenario_comparison = []
        for scenario in LAUNCH_COST_PROFILES:
            try:
                df = st.session_state.get('analysis_input_df')
                if df is None:
                    df = load_asteroid_inputs(results['Type'], results['Asteroid'])
                test_result = compute_economics_enhanced(
                    df, results['Asteroid'], results['Type'], 
                    results['Distance_AU'], results['Eccentricity'], 
                    results['Inclination_deg'], scenario,
                    target_market=results['Target_market'],
                    mission_number=1,
                    use_orbital_refinery=results.get('Use_orbital_refinery', False),
                    total_expected_missions=param_overrides.get('expected_missions', 10),
                    propulsion_architecture=results.get('Propulsion_architecture', 'chemical'),
                    water_to_propellant_fraction=results.get('Water_to_propellant_fraction', 0.0),
                    propellant_depot_type=results.get('Propellant_depot_type') or 'cislunar_depot',
                    return_architecture=results.get('Return_architecture', 'none'),
                    lunar_water_price_case=results.get('Lunar_water_price_case', 'base'),
                    platinum_price_case=results.get('Platinum_price_case', 'base'),
                    pgm_absorption_case=results.get('PGM_absorption_case', 'half'),
                    capture_method=results.get('Capture_method', 'standard'),
                    asteroid_diameter_m=results.get('Asteroid_diameter_m'),
                    research_options=results.get('Research_options')
                )
                
                scenario_comparison.append({
                    'Scenario': scenario.upper(),
                    'Total Cost': f"${test_result['Total_cost']:,.0f}",
                    'Total CAPEX': f"${test_result.get('Total_capex', 0):,.0f}",
                    'Revenue': f"${test_result['Gross_revenue']:,.0f}",
                    'NPV': f"${test_result['NPV_net']:,.0f}",
                    'Positive NPV?': '✅ YES' if test_result['NPV_net'] > 0 else '❌ NO'
                })
            except:
                pass
        
        if scenario_comparison:
            st.dataframe(pd.DataFrame(scenario_comparison), width="stretch", hide_index=True)

# ============================================================================
# TAB 3: DISCOVER CANDIDATES (was Tab 2)
# ============================================================================
with tab3:
    st.markdown("### DISCOVER CANDIDATES")
    with st.expander("How to use Discover"):
        st.markdown("""
        Discover sends your orbital filters to the live NASA/JPL SBDB Query API, then ranks
        the returned objects using the model's round-trip delta-v and resource-screening score.

        - Start with the visible controls and all four resource classes.
        - Open **Advanced JPL filters** only when you need a narrower orbit or a different data policy.
        - **Observed spectrum** means JPL provides a taxonomic measurement.
        - **Speculative scenario** means the model applies your selected class to an otherwise untyped object.
        - Always inspect the composition and diameter basis before treating a ranking as decision-grade.
        """)
        st.markdown('''
#### Where the NPV comes from
The first step retrieves orbital and available physical/taxonomic records from JPL.
The model filters those records and shortlists candidates with its resource/accessibility score.
The economic step then runs the same main economic engine on that shortlist and sorts by NPV.
JPL does not supply the NPV, mine cost, resource yield or selling price.

Discover uses the selected launch/cost scenario, **chemical propulsion**, standard
landing/mining, no additional orbital refinery or water-to-fuel allocation, and a fixed
campaign loaded separately for each resource class. Water cases deliver to lunar orbit;
metal cases return refined cargo to Earth. It does **not** reuse your custom Mission-page
sliders or processing/research controls. Inputs come from the project's resource spreadsheet
when present; otherwise the built-in baseline is 2,000,000 kg feed, 1,000 kg/day mining,
10% discount rate and five sales years. Resource grades use the loader's curated entries
or class assumptions, not a new composition measurement from the JPL search.

NPV is discounted sales less modeled cost under those assumptions. Identical assumed grades
and feed can produce identical revenue for several candidates; their orbits change modeled
travel, fuel and cost. The best-ranked negative NPV is the least negative case, not a profitable
target. The initial shortlist is heuristic, so this is not an exhaustive profitability ranking
of every asteroid. Review the exact per-candidate assumptions below, then test an interesting
target on the Mission page with a deliberate architecture and sensitivity cases.
''')

    col1, col2, col3 = st.columns(3)
    with col1:
        max_deltav = st.slider(
            "MAX ROUND-TRIP DELTA-V (KM/S)", 5.0, 30.0, 20.0, 0.5,
            help="Maximum modeled outbound-plus-return velocity change. Lower values favor accessible targets; this is a screening estimate, not an optimized trajectory."
        )
    with col2:
        min_diameter = st.slider(
            "MINIMUM DIAMETER (KM)", 0.1, 10.0, 0.5, 0.1,
            help="Exclude bodies smaller than this effective spherical diameter. When JPL has no reported diameter, the estimate may use absolute magnitude H and an observed or assumed albedo."
        )
    with col3:
        top_n = st.slider(
            "RESULTS TO RETURN", 5, 50, 15,
            help="Number of highest-scoring candidates to economically screen and display after all filters are applied."
        )

    selected_types = st.multiselect(
        "RESOURCE CLASSES TO SCREEN",
        ['M', 'X', 'S', 'C'],
        default=['M', 'X', 'S', 'C'],
        help="M/X scenarios emphasize metal resources, S uses a stony-metal scenario, and C emphasizes recoverable water. A class may be observed by JPL or explicitly assumed for an untyped body."
    )

    with st.expander("Advanced JPL filters and estimation policy"):
        orbital_col1, orbital_col2 = st.columns(2)
        with orbital_col1:
            min_distance = st.number_input(
                "MINIMUM SEMIMAJOR AXIS (AU)", 0.1, 5.0, 0.8, 0.1,
                help="Lower bound for semimajor axis, the average size of the asteroid's orbit around the Sun. This is not instantaneous distance from Earth."
            )
            max_distance = st.number_input(
                "MAXIMUM SEMIMAJOR AXIS (AU)", 0.2, 6.0, 3.5, 0.1,
                help="Upper bound for semimajor axis. Wider orbits generally increase transfer time and energy, but eccentricity and inclination also matter."
            )
            max_eccentricity = st.number_input(
                "MAXIMUM ECCENTRICITY", 0.0, 0.99, 0.5, 0.05,
                help="Maximum orbital elongation. Zero is circular; larger values indicate a more elongated orbit and typically more demanding rendezvous geometry."
            )
            max_inclination = st.number_input(
                "MAXIMUM INCLINATION (DEGREES)", 0.0, 90.0, 30.0, 1.0,
                help="Maximum tilt relative to the ecliptic plane. High inclination generally increases plane-change delta-v."
            )
        with orbital_col2:
            include_estimated = st.checkbox(
                "Estimate missing diameters from JPL absolute magnitude (H)",
                value=True,
                help="Uses the official CNEOS H/albedo spherical-equivalent formula. The result is labelled estimated because uncertainty in H and especially albedo can materially change diameter."
            )
            speculative_choice = st.selectbox(
                "UNTYPED-ASTEROID COMPOSITION SCENARIO",
                ["Do not assume composition", "C", "S", "M", "X"],
                index=1,
                help="JPL has orbital data for many objects without a measured spectral class. Selecting a class includes those objects under a clearly labelled what-if composition; it does not convert the assumption into JPL data."
            )
            max_jpl_records = st.selectbox(
                "MAXIMUM JPL RECORDS TO SCAN",
                [1000, 5000, 10000, 25000],
                index=2,
                help="Caps the number of matching JPL records downloaded before local delta-v and resource screening. Larger scans improve coverage but take longer."
            )
            include_x_m_candidates = st.checkbox(
                "Include X-complex bodies as possible M candidates",
                value=True,
                help="When M is selected, also admit observed X-complex bodies with measured albedo from 0.10 to 0.30. They remain labelled X and are only M candidates—not confirmed metallic asteroids."
            )
    
    search_button = st.button(
        "SEARCH LIVE JPL DATABASE", width="stretch", key="search_btn",
        help="Run the population query, deduplicate by JPL SPK-ID, apply the model filters, and economically screen the highest-ranked candidates."
    )
    st.caption('Economic screening uses its own baseline, not custom Mission settings. '
        f"Cost scenario: {LAUNCH_COST_PROFILES[cost_scenario]['label']}. "
        'Open “How to use Discover” for the full calculation basis.')
    
    if search_button and min_distance >= max_distance:
        st.error("Maximum semimajor axis must be greater than the minimum.")
    elif search_button and not selected_types:
        st.error("Select at least one resource class to screen.")
    elif search_button and selected_types:
        with st.spinner("Searching..."):
            try:
                candidates = find_profitable_asteroids(
                    max_delta_v=max_deltav,
                    asteroid_types=selected_types,
                    min_diameter=min_diameter,
                    min_distance=min_distance,
                    max_distance=max_distance,
                    max_eccentricity=max_eccentricity,
                    max_inclination=max_inclination,
                    top_n=top_n,
                    include_estimated=include_estimated,
                    speculative_type=(None if speculative_choice == "Do not assume composition" else speculative_choice),
                    include_x_m_candidates=include_x_m_candidates,
                    max_jpl_records=max_jpl_records,
                    return_details=True,
                )

                if candidates:
                    matched = candidates[0].get('jpl_population_matches', 0)
                    st.success(
                        f"Returned {len(candidates)} ranked candidates from a live JPL query "
                        f"matching {matched:,} orbital records."
                    )
                    candidate_preview = pd.DataFrame([{
                        'Asteroid': c['name'],
                        'Type used': c['type'],
                        'Observed spectrum': c.get('spectral_class') or '—',
                        'Diameter km': round(c['diameter_km'], 3),
                        'Diameter basis': c['diameter_quality'],
                        'Composition basis': c['data_quality'],
                        'Metallicity basis': c.get('metallicity_basis', '—'),
                        'Δv km/s': round(c['delta_v'], 2),
                    } for c in candidates])
                    st.markdown("#### JPL QUERY RESULTS AND ASSUMPTIONS")
                    st.dataframe(candidate_preview, width="stretch", hide_index=True)
                else:
                    st.warning(
                        "No candidates passed every filter. Expand the orbital filters or choose an "
                        "explicit untyped-asteroid composition scenario."
                    )
                
                with st.spinner("Running economic screening..."):
                    df_screen = quick_screen_analysis(candidates, cost_scenario)
                
                if not df_screen.empty:
                    st.markdown("#### CANDIDATE RANKINGS")
                    st.caption('Sorted by modeled NPV, highest first. All currency is USD; negative values are losses under the screening assumptions.')
                    ranking_columns = ['Asteroid', 'Type', 'Delta_v_kms', 'Mission_years', 'Total_cost', 'Gross_revenue', 'NPV']
                    st.dataframe(df_screen[ranking_columns].rename(columns={
                        'Type': 'Resource class', 'Delta_v_kms': 'Round-trip delta-v (km/s)',
                        'Mission_years': 'Mission duration (years)', 'Total_cost': 'Total cost',
                        'Gross_revenue': 'Gross revenue'}), hide_index=True)
                    with st.expander('Exact screening assumptions and provenance by candidate'):
                        assumptions = df_screen.drop(columns=['Total_cost', 'Gross_revenue', 'NPV', 'ROI_%']).rename(columns={
                            'Type': 'Resource class', 'Distance_AU': 'Semimajor axis (AU)',
                            'Delta_v_kms': 'Round-trip delta-v (km/s)', 'Mission_years': 'Mission duration (years)',
                            'Data_source': 'Resource / market assumption label', 'Orbit_source': 'Orbit source',
                            'Composition_quality': 'Composition basis', 'Diameter_quality': 'Diameter basis',
                            'Diameter_km': 'Diameter (km)', 'Screening_return_architecture': 'Return architecture',
                            'Screening_propulsion': 'Propulsion', 'Screening_feed_kg': 'Scheduled feed (kg)',
                            'Screening_mining_rate_kg_day': 'Mining rate (kg/day)',
                            'Screening_discount_rate': 'Discount rate', 'Screening_sales_years': 'Sales period (years)',
                            'Screening_water_grade_pct': 'Water grade (%)', 'Screening_PGM_grade_ppm': 'PGM grade (ppm)',
                            'Screening_capture_method': 'Capture method'})
                        st.dataframe(assumptions, hide_index=True)
                    
                    st.markdown("---")
                    st.markdown("#### ANALYSIS")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        fig = px.bar(df_screen, y='Asteroid', x='NPV', orientation='h',
                                   color='NPV',
                                   color_continuous_scale='purples',
                                   labels={'NPV': 'Modeled NPV (USD)'})
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(color='#c9d1d9'),
                            title="Modeled NPV comparison", coloraxis_showscale=False,
                            height=max(460, len(df_screen) * 32), margin=dict(l=130, r=25, t=55, b=55),
                            yaxis=dict(categoryorder='array', categoryarray=df_screen['Asteroid'].tolist()[::-1]),
                            xaxis=dict(tickprefix='$', tickformat='.3s')
                        )
                        fig.update_traces(hovertemplate='%{y}<br>NPV: $%{x:,.0f}<extra></extra>')
                        fig.add_vline(x=0, line_dash="dash", line_color="#58a6ff")
                        st.plotly_chart(fig, width="stretch")
                    
                    with col2:
                        fig = px.scatter(df_screen, x='Delta_v_kms', y='NPV',
                                       size='Distance_AU', color='Type',
                                       hover_name='Asteroid',
                                       labels={'Delta_v_kms': 'Round-trip delta-v (km/s)',
                                               'NPV': 'Modeled NPV (USD)', 'Distance_AU': 'Semimajor axis (AU)',
                                               'Type': 'Resource class'}, hover_data={'NPV': ':,.0f'})
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(color='#c9d1d9'),
                            title="Delta-v versus modeled NPV", height=max(460, len(df_screen) * 32),
                            margin=dict(l=65, r=25, t=55, b=55),
                            yaxis=dict(tickprefix='$', tickformat='.3s')
                        )
                        st.plotly_chart(fig, width="stretch")
                        st.caption('Bubble size represents semimajor axis, not resource mass or confidence. Delta-v is a screening estimate, not an optimized trajectory.')
                    
                    csv = df_screen.to_csv(index=False)
                    st.download_button(
                        label="DOWNLOAD RESULTS",
                        data=csv,
                        file_name=f"screening_{cost_scenario}.csv",
                        mime="text/csv"
                    )
                    
            except Exception as e:
                st.error(f"Search failed: {str(e)}")

# ============================================================================
# TAB 4: BATCH COMPARISON (was Tab 3)
# ============================================================================
with tab4:
    st.markdown("### COMPARE MULTIPLE ASTEROIDS")
    with st.expander("How to use Compare"):
        st.markdown("""
        Use the same launch-cost scenario to screen several named targets side by side.
        Comparisons use lunar-orbit water delivery and refined metal return to Earth.
        Manual mode accepts one JPL-recognized designation per line; Presets loads a curated group.
        Compare NPV together with type, delta-v, duration, and data source—not NPV alone.
        """)
    
    input_method = st.radio(
        "INPUT METHOD", ["MANUAL", "PRESETS"], horizontal=True,
        help="Manual lets you supply your own targets; Presets provides representative groups for a quick comparison."
    )
    
    if input_method == "MANUAL":
        asteroid_input = st.text_area(
            "ASTEROID NAMES",
            value="3554 Amun\n16 Psyche\n433 Eros",
            height=150,
            placeholder="Enter one asteroid per line...",
            help="Enter a JPL number, name, or provisional designation on each line. Spelling and designation format should be recognizable by JPL SBDB."
        )
        asteroid_list = [a.strip() for a in asteroid_input.split('\n') if a.strip()]
    else:
        preset = st.selectbox(
            "PRESET",
            ["Near-Earth", "Metallic", "Sample Return", "Mixed"],
            help="Load a curated comparison group. Presets do not imply equal data quality or mission readiness."
        )
        
        presets = {
            "Near-Earth": ["3554 Amun", "433 Eros", "1986 DA", "4660 Nereus"],
            "Metallic": ["16 Psyche", "21 Lutetia", "216 Kleopatra", "22 Kalliope"],
            "Sample Return": ["101955 Bennu", "162173 Ryugu", "25143 Itokawa"],
            "Mixed": ["3554 Amun", "16 Psyche", "101955 Bennu", "433 Eros"]
        }
        
        asteroid_list = presets[preset]
    
    compare_button = st.button(
        "COMPARE TARGETS", width="stretch", key="compare_btn",
        help="Retrieve each target and calculate its baseline economics under the currently selected launch-cost scenario."
    )
    
    if compare_button and asteroid_list:
        with st.spinner(f"Analyzing {len(asteroid_list)} asteroids..."):
            try:
                results = []
                progress_bar = st.progress(0)
                
                for idx, asteroid in enumerate(asteroid_list):
                    try:
                        t, s, alb, a, e, i = classify_asteroid_sbdb(asteroid)
                        df = load_asteroid_inputs(t, asteroid)
                        res = compute_economics_enhanced(df, asteroid, t, a, e, i, cost_scenario)
                        if res:
                            results.append(res)
                        progress_bar.progress((idx + 1) / len(asteroid_list))
                    except Exception as e:
                        st.warning(f"Skipped {asteroid}: {str(e)}")
                
                progress_bar.empty()
                
                if results:
                    df_results = pd.DataFrame(results)
                    
                    st.success(f"Analyzed {len(results)} asteroids")
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        profitable = (df_results['NPV_net'] > 0).sum()
                        st.metric("PROFITABLE", f"{profitable}/{len(results)}")
                    with col2:
                        best_npv = df_results['NPV_net'].max()
                        st.metric("BEST NPV", f"${best_npv:,.0f}")
                    with col3:
                        avg_deltav = df_results['Delta_v_kms'].mean()
                        st.metric("AVG DELTA-V", f"{avg_deltav:.1f} km/s")
                    with col4:
                        avg_duration = df_results['Total_mission_years'].mean()
                        st.metric("AVG DURATION", f"{avg_duration:.1f} years")
                    
                    st.markdown("---")
                    st.markdown("#### RESULTS")
                    
                    display_cols = ['Asteroid', 'Type', 'Distance_AU', 'Delta_v_kms', 
                                  'Total_mission_years', 'Total_cost', 'Gross_revenue', 'NPV_net']
                    st.dataframe(df_results[display_cols], width="stretch")
                    
                    st.markdown("---")
                    st.markdown("#### COMPARISON CHARTS")
                    
                    fig = make_subplots(
                        rows=2, cols=2,
                        subplot_titles=('NPV', 'DELTA-V', 'COST VS REVENUE', 'DURATION'),
                        specs=[[{'type': 'bar'}, {'type': 'bar'}],
                              [{'type': 'scatter'}, {'type': 'bar'}]]
                    )
                    
                    asteroids = df_results['Asteroid'].tolist()
                    colors_npv = ['#22c55e' if npv > 0 else '#ef4444' for npv in df_results['NPV_net']]
                    
                    fig.add_trace(go.Bar(x=asteroids, y=df_results['NPV_net'], 
                                        marker_color=colors_npv), row=1, col=1)
                    fig.add_trace(go.Bar(x=asteroids, y=df_results['Delta_v_kms'],
                                        marker_color='#58a6ff'), row=1, col=2)
                    fig.add_trace(go.Scatter(x=df_results['Total_cost'], y=df_results['Gross_revenue'],
                                            mode='markers+text', text=asteroids, 
                                            marker=dict(size=12, color=colors_npv)),
                                 row=2, col=1)
                    fig.add_trace(go.Bar(x=asteroids, y=df_results['Total_mission_years'],
                                        marker_color='#c026d3'), row=2, col=2)
                    
                    fig.update_layout(
                        height=800,
                        showlegend=False,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#c9d1d9')
                    )
                    st.plotly_chart(fig, width="stretch")
                    
                    csv = df_results.to_csv(index=False)
                    st.download_button("DOWNLOAD RESULTS", csv, 
                                     f"batch_{cost_scenario}.csv", "text/csv")
                    
            except Exception as e:
                st.error(f"Batch analysis failed: {str(e)}")


# ============================================================================
# TAB 5: 3D VISUALIZATION
# ============================================================================
with tab5:
    st.markdown("### VISUAL TOOLS")
    with st.expander("How to use Visual Tools"):
        st.markdown("""
        These tools help communicate relationships that are difficult to see in a table.
        Use a sensitivity surface to test two assumptions, an orbital map to compare geometry,
        or a dashboard to compare several named targets. They are exploratory views and do not
        replace trajectory optimization or uncertainty analysis.
        """)
    
    viz_type = st.selectbox(
        "VISUALIZATION TYPE",
        ["3D Sensitivity Surface", "Orbital Map", "Multi-Asteroid Dashboard"],
        help="Choose whether to explore assumption sensitivity, approximate heliocentric orbits, or multi-target economic metrics."
    )
    
    if viz_type == "3D Sensitivity Surface":
        st.markdown("#### 3D Sensitivity Surface")
        
        asteroid_3d = st.text_input(
            "ASTEROID", value="3554 Amun", key="viz_asteroid_3d",
            help=UI_HELP['asteroid']
        )
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            x_var = st.selectbox("X-AXIS VARIABLE", 
                ["PGM Recovery Yield", "PGM Grade (Pt+Ir+Rh)", "Discount Rate (real)",
                 "Targeted Mined Regolith", "Bulk Water Abundance",
                 "Water Liberation Yield"], key="x_var_3d",
                help="First model assumption varied across the sensitivity surface.")
            x_vals = st.text_input(
                "X VALUES (comma-separated)", "0.4, 0.5, 0.6, 0.7, 0.8", key="x_vals_3d",
                help="Numeric test points for the X-axis. Use fractions for yields and discount rates unless the selected parameter is explicitly a mass or ppm value."
            )
        
        with col2:
            y_var = st.selectbox("Y-AXIS VARIABLE",
                ["PGM Grade (Pt+Ir+Rh)", "Discount Rate (real)", "PGM Recovery Yield",
                 "Targeted Mined Regolith", "Bulk Water Abundance",
                 "Water Liberation Yield"], key="y_var_3d",
                help="Second assumption varied across the sensitivity surface. Choose a different variable from the X-axis for an informative chart.")
            y_vals = st.text_input(
                "Y VALUES (comma-separated)", "50, 75, 100, 125, 150", key="y_vals_3d",
                help="Numeric test points for the Y-axis, using the units of the selected assumption."
            )
        
        with col3:
            z_metric = st.selectbox(
                "Z-AXIS METRIC", ["NPV_net", "ROI", "Total_cost"], key="z_metric_3d",
                help="Output shown by the surface: net present value, return on investment, or total mission cost."
            )
        
        if st.button("GENERATE 3D SURFACE", width="stretch", key="gen_3d", help="Calculate every X/Y combination and render the selected output metric as a surface."):
            with st.spinner("Generating 3D surface..."):
                try:
                    x_values = [float(v.strip()) for v in x_vals.split(',')]
                    y_values = [float(v.strip()) for v in y_vals.split(',')]
                    
                    fig = plot_3d_sensitivity_surface(
                        asteroid_3d, x_var, x_values, y_var, y_values,
                        z_metric, cost_scenario)
                    if fig:
                        st.plotly_chart(fig, width="stretch")
                        st.success("3D surface generated! Rotate with mouse, zoom with scroll.")
                except Exception as e:
                    st.error(f"Failed to generate surface: {e}")
    
    elif viz_type == "Orbital Map":
        st.markdown("#### 3D Orbital Map")
        
        orbit_asteroids = st.text_area(
            "ASTEROIDS TO PLOT (one per line)",
            "3554 Amun\n16 Psyche\n433 Eros",
            height=100,
            key="orbit_asteroids",
            help="Enter one JPL-recognized target per line. The map uses simplified orbital elements and is not an ephemeris or encounter trajectory."
        )
        
        if st.button("GENERATE ORBITAL MAP", width="stretch", key="gen_orbit", help="Retrieve orbital elements and plot approximate heliocentric orbit shapes for the listed targets."):
            with st.spinner("Generating orbital map..."):
                try:
                    asteroid_list = [a.strip() for a in orbit_asteroids.split('\n') if a.strip()]
                    fig = plot_orbital_map_3d(asteroid_list)
                    if fig:
                        st.plotly_chart(fig, width="stretch")
                        st.success("Orbital map generated! Earth orbit shown in blue.")
                except Exception as e:
                    st.error(f"Failed to generate map: {e}")
    
    else:  # Multi-Asteroid Dashboard
        st.markdown("#### Multi-Asteroid Dashboard")
        
        dashboard_asteroids = st.text_area(
            "ASTEROIDS FOR DASHBOARD (one per line)",
            "3554 Amun\n16 Psyche\n433 Eros\n1036 Ganymed",
            height=120,
            key="dashboard_asteroids",
            help="Enter one asteroid per line for a shared comparison dashboard."
        )
        
        if st.button("GENERATE DASHBOARD", width="stretch", key="gen_dashboard", help="Calculate and chart the main economic and orbital metrics for all listed targets."):
            with st.spinner("Analyzing asteroids and generating dashboard..."):
                try:
                    asteroid_list = [a.strip() for a in dashboard_asteroids.split('\n') if a.strip()]
                    fig = plot_multi_asteroid_dashboard(asteroid_list, cost_scenario)
                    if fig:
                        st.plotly_chart(fig, width="stretch")
                        st.success("Dashboard generated! Compare NPV, costs, and orbital characteristics.")
                except Exception as e:
                    st.error(f"Failed to generate dashboard: {e}")
                    import traceback
                    st.code(traceback.format_exc())

# ============================================================================
# TAB 6: DATABASE
# ============================================================================
with tab6:
    st.markdown("### METHODS & DATA")
    st.caption("Definitions, assumptions, data provenance, model limitations, and operating guidance.")
    
    st.markdown(f"""
    **Discovery Coverage:** Live JPL SBDB population query (up to 25,000 records per search)  
    **Asteroids with Real PGM Data:** {len(KNOWN_PGM_DATA)}  
    **Water markets** · {len(WATER_MARKET_BY_DESTINATION)} destinations\\
    **Cost Scenarios:** {len(LAUNCH_COST_PROFILES)} evidence-labelled launch cases  
    **Model Version:** v4.2  
    **Data Sources:** NASA/JPL SBDB Query API, mission data, spectral surveys, meteorite analogs
    """)
    
    # Phase 1 Cost Model Overview
    st.markdown("---")
    st.markdown("### COST MODEL COMPONENTS")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Launch & Operations")
        st.markdown(f"""
        - Launch to orbit (${LAUNCH_COST_PROFILES['current']['launch_cost_per_kg']:,.0f}/kg current benchmark)
        - Propellant for transfers
        - Mission operations & control
        - Earth reentry systems
        """)
        
        st.markdown("#### Spacecraft Hardware")
        st.markdown("""
        - Spacecraft bus ($50M-$150M)
        - Mining equipment ($200M-$500M)
        - Processing plant ($100M-$300M)
        - Power systems (~$22M for 150 kW)
        - Storage & return systems
        """)
    
    with col2:
        st.markdown("#### Development & Operations")
        st.markdown("""
        - R&D amortization ($200M first mission)
        - Mission consumables ($15M/mission)
        - Propulsion systems ($40M)
        - System integration
        """)
        
        st.markdown("#### Revenue Models")
        st.markdown("""
        - **PGMs:** Dynamic multi-year pricing
        - **Water:** Destination-based markets
        - Market saturation analysis
        - Price recovery over time
        """)
    
    # Cost scenario comparison
    st.markdown("---")
    st.markdown("### 📊 COST SCENARIO COMPARISON")
    
    scenario_data = []
    for scenario, launch_profile in LAUNCH_COST_PROFILES.items():
        capex = SPACECRAFT_CAPEX[launch_profile.get('capex_tier', 'current')]
        scenario_data.append({
            'Scenario': launch_profile['label'],
            'Launch Cost/kg': f"${launch_profile['launch_cost_per_kg']:,.0f}",
            'Price Basis': launch_profile['evidence_status'],
            'Spacecraft Bus': f"${capex['spacecraft_bus']['typical']/1_000_000:.0f}M",
            'Mining Equipment': f"${capex['mining_equipment']['typical']/1_000_000:.0f}M",
            'Development/Mission': f"${capex['development_amortization']['per_mission_cost']/1_000_000:.0f}M",
            'Typical Total': f"$1.0B+" if launch_profile.get('capex_tier') == 'current' else f"$600M+" if launch_profile.get('capex_tier') == 'starship' else "$400M+"
        })
    
    st.dataframe(pd.DataFrame(scenario_data), width="stretch", hide_index=True)
    
    st.info("Mission cost includes launch, propulsion, operations, spacecraft hardware, mining and processing equipment, development, transportation, and infrastructure selected by the user.")
    
    st.markdown("---")
    st.markdown("#### Curated resource-grade entries")
    st.caption('These are the loader’s stored resource assumptions and source labels. '
        'A mission observation or spectral classification is not automatically a measured bulk PGM grade. '
        'Review the original evidence before using an entry as an assay.')
    
    db_data = []
    for name, data in KNOWN_PGM_DATA.items():
        db_data.append({
            'Asteroid': name,
            'PGM (ppm)': data['pgm_ppm'],
            'Source': data['source'],
            'Confidence': data['confidence']
        })
    
    df_db = pd.DataFrame(db_data)
    st.dataframe(df_db, width="stretch", height=400)
    
    st.info("Discover searches the live JPL SBDB population rather than a fixed local list. The returned population depends on your orbital filters and scan limit.")
    
    st.markdown("---")
    st.markdown("### HOW TO USE THIS MODEL")
    
    with st.expander("🚀 QUICK START GUIDE", expanded=True):
        st.markdown("""
        **1. SINGLE ASTEROID ANALYSIS**
        - Go to **MISSION**
        - Enter asteroid name (e.g., "3554 Amun" or "16 Psyche")
        - Select the target market, a compatible delivery architecture and propulsion
        - Click **RUN MISSION ANALYSIS**
        - View economics, timeline, and cost breakdown
        
        **2. DISCOVER NEW CANDIDATES**
        - Go to **DISCOVER**
        - Set filters (delta-v, distance, asteroid types)
        - Click **SEARCH DATABASE** to find profitable targets
        - Check the diameter and composition basis before interpreting rankings
        
        **3. COMPARE MULTIPLE ASTEROIDS**
        - Go to **COMPARE**
        - Enter asteroids manually or choose a preset
        - Click **COMPARE** to see side-by-side analysis
        - Download results as CSV
        
        **4. RESULT DIAGNOSTICS**
        - Run a mission, then open **RESULT DETAILS**
        - Inspect cost shares, market saturation, price paths, and infrastructure comparisons
        
        **5. 3D VISUALIZATIONS**
        - Go to **VISUAL TOOLS**
        - Generate 3D sensitivity surfaces
        - View orbital maps showing asteroid positions
        - Create multi-asteroid dashboards

        **6. METHODS AND SOURCES**
        - Use this page to review assumptions, definitions, caveats, and primary-source links
        """)
    
    with st.expander("📊 UNDERSTANDING THE RESULTS"):
        st.markdown("""
        **Key Metrics:**
        - **NPV (Net Present Value):** Profit after accounting for time value of money. Positive = profitable.
        - **ROI (Return on Investment):** Percentage return. Higher = better.
        - **Delta-v:** Fuel requirement in km/s. Lower = easier/cheaper mission.
        - **Mission Duration:** Total years from Earth departure to return.
        
        **Cost Components:**
        - **Launch Cost:** Getting spacecraft/equipment to orbit
        - **Propellant Cost:** Fuel for the journey
        - **Operations Cost:** Mission control, communications, maintenance
        - **Reentry Cost:** Bringing resources back to Earth
        
        **Revenue Sources:**
        - **PGMs (M/S/X-types):** Platinum group metals (Pt, Pd, Rh, Ir, Os, Ru)
        - **Water (C-types):** For propellant, life support, or sale in orbit
        
        **Data Quality:**
        - **Real:** From actual missions or detailed spectral analysis
        - **Estimated:** Based on asteroid type and meteorite analogs
        """)
    
    with st.expander("⚙️ COST SCENARIOS"):
        for key, profile in LAUNCH_COST_PROFILES.items():
            st.markdown(
                f"**{profile['label']} — ${profile['launch_cost_per_kg']:,.0f}/kg**  \n"
                f"{profile['notes']}"
            )
        st.caption(
            "The $150/kg case is optimistic rather than central. The $20/kg case "
            "represents the speculative $10-$20/kg range and is an extreme stress test."
        )
    
    with st.expander("🎯 ASTEROID TYPES"):
        st.markdown("""
        **M-TYPE** - Metallic asteroids
        - High PGM content (50-150 ppm typical)
        - Composed of iron-nickel with platinum group metals
        - Potential exposed planetary cores
        - Examples: 16 Psyche, 21 Lutetia, 216 Kleopatra
        
        **S-TYPE** - Stony asteroids
        - Moderate metal content (20-85 ppm)
        - Most common near-Earth asteroids
        - Mix of silicates and metals
        - Examples: 433 Eros, 25143 Itokawa, 1036 Ganymed
        
        **C-TYPE** - Carbonaceous asteroids
        - May contain hydrated minerals or ice; recoverable water fraction is highly target-dependent
        - Low metal content (<1 ppm)
        - Good for propellant/life support
        - Examples: 101955 Bennu, 162173 Ryugu, 1 Ceres
        
        **X-TYPE** - Spectrally ambiguous X-complex
        - Can include metallic, enstatite-rich, or dark primitive bodies
        - Requires albedo, radar, thermal, or direct-sample evidence before treating it as metal-rich
        """)
    
    with st.expander("💡 TIPS & BEST PRACTICES"):
        st.markdown("""
        **Finding Profitable Asteroids:**
        1. Start with **DISCOVER** and use a lower round-trip delta-v ceiling for more accessible missions
        2. Focus on M-types and X-types for high-value PGM content
        3. Look for asteroids within 1.5 AU for shorter mission times
        
        **Sensitivity Analysis:**
        - Test **PGM Recovery Yield** (0.4-0.8) - most critical parameter for M-types
        - Test **Discount Rate** (0.05-0.15) - affects long-duration missions most
        - Change one assumption at a time or use a 3D surface for two-variable interactions
        
        **Cost Optimization:**
        - Reusable spacecraft can reduce costs by 70% on subsequent missions
        - Water from C-types can be used as propellant for other missions
        - Metallic asteroids closer than 1.2 AU are often most profitable
        
        **Common Issues:**
        - Negative NPV? Check if future cost scenarios make it profitable
        - High delta-v? Look for closer asteroids with lower inclination
        - Long mission duration? Consider multi-mission reusability
        """)
    
    st.markdown("---")
    st.markdown("### DATA SOURCES & REFERENCES")

    source_rows = []
    for source in MODEL_SOURCES.values():
        source_rows.append({
            'Source': source['title'],
            'Used For': source['use'],
            'Evidence': source['type'],
            'Link': source['url']
        })
    st.dataframe(
        pd.DataFrame(source_rows),
        width="stretch",
        hide_index=True,
        column_config={
            'Link': st.column_config.LinkColumn('Primary Source')
        }
    )

    with st.expander("🔬 PROPULSION AND RETURN ASSUMPTIONS", expanded=True):
        propulsion_rows = []
        for key, profile in PROPULSION_ARCHITECTURES.items():
            source = MODEL_SOURCES[profile['source_key']]
            propulsion_rows.append({
                'Architecture': profile['label'],
                'Chemical Isp (s)': profile['chemical_isp_s'],
                'Electric Isp (s)': profile['electric_isp_s'],
                'Transfer-time factor': profile['transfer_time_multiplier'],
                'Additional CAPEX': profile['additional_capex'],
                'Status': profile['evidence_status'],
                'Source': source['url']
            })
        st.dataframe(
            pd.DataFrame(propulsion_rows), width="stretch",
            hide_index=True,
            column_config={'Source': st.column_config.LinkColumn('Source')}
        )
        st.caption(
            "NASA source values anchor propulsion performance. Transfer-time factors, "
            "architecture CAPEX, tug structural fraction, xenon price, and return-vehicle "
            "costs remain transparent modeled assumptions rather than vendor quotes."
        )
    
    with st.expander("📚 SCIENTIFIC REFERENCES"):
        st.markdown("""
        **NASA Missions:**
        - NEAR Shoemaker (433 Eros, 2000-2001)
        - Hayabusa (25143 Itokawa, 2005)
        - Hayabusa2 (162173 Ryugu, 2018-2019)
        - OSIRIS-REx (101955 Bennu, 2018-2021)
        - Rosetta (21 Lutetia flyby, 2010)
        - Psyche Mission (launched 2023; solar-electric cruise)
        
        **Key Studies:**
        - Lewis, J.S. (1997) "Mining the Sky" - Asteroid composition estimates
        - Shepard et al. (2017) - 16 Psyche radar analysis
        - Elvis, M. (2014) "How Many Ore-Bearing Asteroids?"
        - Sonter, M. (1997) "The Technical and Economic Feasibility of Mining..."
        
        **Databases:**
        - NASA Small-Body Database (SBDB)
        - JPL Horizons System
        - Minor Planet Center
        - Planetary Data System (PDS)
        """)


# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #8b949e; padding: 2rem; font-size: 0.75rem; font-family: Inter, sans-serif; letter-spacing: 0.1em;'>
    <p style='margin-bottom: 0.5rem;'>ASTEROID MINING ECONOMIC ANALYSIS v3.5</p>
    <p style='color: #58a6ff;'>NASA SMALL-BODY DATABASE</p>
</div>
""", unsafe_allow_html=True)
