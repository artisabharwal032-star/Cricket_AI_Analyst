import os
import pandas as pd
import streamlit as st

# -----------------------------------------------------------------------------
# 1. Page Configuration & Custom CSS
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CricketAI - Tactical Intelligence Hub",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Glassmorphism & Modern Executive Styling
st.markdown("""
<style>
    /* Animated Live Telemetry Pulse Dot */
    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(52, 211, 153, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 8px rgba(52, 211, 153, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(52, 211, 153, 0); }
    }
    .pulse-green {
        display: inline-block;
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #34d399;
        animation: pulse 2s infinite;
        margin-right: 6px;
    }
    .sidebar-telemetry-badge {
        background: #1e293b;
        border: 1px solid #334155;
        padding: 8px 12px;
        border-radius: 8px;
        color: #38bdf8;
        font-size: 12px;
        font-weight: 600;
        margin-bottom: 15px;
    }

    /* Metric Card Container */
    .kpi-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.25);
        transition: transform 0.2s ease-in-out;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        border-color: #38bdf8;
    }
    .kpi-value {
        font-size: 32px;
        font-weight: 800;
        color: #38bdf8;
        margin-top: 4px;
        font-family: 'SF Pro Display', -apple-system, Roboto, sans-serif;
    }
    .kpi-label {
        font-size: 12px;
        font-weight: 600;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1.2px;
    }
    
    /* Status Badges */
    .status-badge-fused {
        background-color: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border: 1px solid #059669;
        padding: 6px 16px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 700;
        display: inline-block;
    }
    .status-badge-pending {
        background-color: rgba(245, 158, 11, 0.15);
        color: #fbbf24;
        border: 1px solid #d97706;
        padding: 6px 16px;
        border-radius: 20px;
        font-size: 13px;
        font-weight: 700;
        display: inline-block;
    }
    
    /* Hero Banner */
    .hero-container {
        background: linear-gradient(90deg, #0f172a 0%, #1e1b4b 100%);
        border: 1px solid #312e81;
        border-radius: 16px;
        padding: 28px;
        margin-bottom: 25px;
    }
    .hero-title {
        font-size: 32px;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
    }
    .hero-subtitle {
        font-size: 15px;
        color: #a5b4fc;
        margin-top: 6px;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Path Resolution & Data Loading Gate
# -----------------------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
FUSED_EXCEL_PATH = os.path.join(SCRIPT_DIR, "data", "processed", "fused_cricket_data.xlsx")

def is_fusion_completed() -> bool:
    """Checks if the fused dataset exists on disk."""
    return os.path.exists(FUSED_EXCEL_PATH)

@st.cache_data(ttl=60)
def load_fused_data():
    """Loads fused data safely."""
    try:
        df = pd.read_excel(FUSED_EXCEL_PATH, sheet_name="Final Fusion")
        return df
    except Exception as e:
        st.error(f"Error loading fused dataset: {e}")
        return None

# -----------------------------------------------------------------------------
# 3. Header & Status Bar
# -----------------------------------------------------------------------------
# Render Live Indicator in Sidebar
st.sidebar.markdown("""
<div class="sidebar-telemetry-badge">
    <span class="pulse-green"></span> Live Telemetry Stream Connected
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-container">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <div class="hero-title">🏏 CricketAI Tactical Intelligence Platform</div>
            <div class="hero-subtitle">Real-Time Telemetry, Environmental Weather Fusion & LLM RAG Analytics</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 4. Conditional Rendering Logic (Before vs. After Fusion)
# -----------------------------------------------------------------------------
fusion_active = is_fusion_completed()

if not fusion_active:
    # =========================================================================
    # PRE-FUSION VIEW: Displayed BEFORE fusion pipeline is executed
    # =========================================================================
    st.markdown('<span class="status-badge-pending">⚠️ Status: Baseline State (Pre-Fusion)</span>', unsafe_allow_html=True)
    st.write("")
    
    st.info("👋 **Welcome to CricketAI Platform!** The pipeline has not fused API data into the master sheet yet.")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🚀 Next Steps to Complete Fusion:")
        st.markdown("""
        To view fused player telemetry, weather metrics, and live sentiment analysis:
        
        1. Navigate to the **Data Fusion** page from the sidebar menu.
        2. Click **Execute Fusion Pipeline** to fetch live API data.
        3. Return to this home page or open **AI Chat** to query the grounded LLM.
        """)
        
        st.write("---")
        st.markdown("#### 📂 Baseline Datasets Available")
        raw_path = os.path.join(SCRIPT_DIR, "data", "raw", "original_player_stats.csv")
        if os.path.exists(raw_path):
            df_raw = pd.read_csv(raw_path)
            st.caption(f"Original Player Dataset ({len(df_raw)} records loaded)")
            st.dataframe(df_raw.head(5), use_container_width=True)
        else:
            st.warning("Original baseline dataset missing from `data/raw/`.")

    with col2:
        st.markdown("""
        <div style="background: #1e293b; padding: 20px; border-radius: 12px; border: 1px solid #334155;">
            <h4 style="margin-top:0; color:#38bdf8;">📊 Pipeline Status</h4>
            <hr style="border-color:#334155;">
            <p>❌ <b>Fused Dataset:</b> Not Found</p>
            <p>⏳ <b>Live Weather API:</b> Pending Execution</p>
            <p>⏳ <b>News Sentiment API:</b> Pending Execution</p>
            <p>🤖 <b>LLM Grounding Context:</b> Baseline Only</p>
        </div>
        """, unsafe_allow_html=True)

else:
    # =========================================================================
    # POST-FUSION VIEW: Displayed AFTER fusion pipeline is executed
    # =========================================================================
    df_fused = load_fused_data()
    
    if df_fused is not None:
        st.markdown('<span class="status-badge-fused">✅ Status: Fused Telemetry Active & Operational</span>', unsafe_allow_html=True)
        st.write("")
        st.subheader("📊 Fused Dataset Overview")

        # Top KPI Metrics Cards
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        
        with kpi1:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Players Fused</div>
                <div class="kpi-value">{len(df_fused)}</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi2:
            teams_count = df_fused['team'].nunique() if 'team' in df_fused.columns else 0
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">Monitored Teams</div>
                <div class="kpi-value">{teams_count}</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi3:
            venues_count = df_fused['venue'].nunique() if 'venue' in df_fused.columns else 0
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">Active Venues</div>
                <div class="kpi-value">{venues_count}</div>
            </div>
            """, unsafe_allow_html=True)

        with kpi4:
            avg_hum = f"{df_fused['humidity'].mean():.1f}%" if 'humidity' in df_fused.columns else "N/A"
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">Avg Venue Humidity</div>
                <div class="kpi-value">{avg_hum}</div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.write("")

        # Interactive Data Filter Controls
        ctrl_col1, ctrl_col2, ctrl_col3 = st.columns([2, 2, 2])
        
        with ctrl_col1:
            search_query = st.text_input("🔍 Search Player", "")
            
        with ctrl_col2:
            if 'team' in df_fused.columns:
                team_list = ["All Teams"] + list(df_fused['team'].unique())
                selected_team = st.selectbox("Filter by Team", team_list)
            else:
                selected_team = "All Teams"
                
        with ctrl_col3:
            if 'role' in df_fused.columns:
                role_list = ["All Roles"] + list(df_fused['role'].unique())
                selected_role = st.selectbox("Filter by Role", role_list)
            else:
                selected_role = "All Roles"

        # Apply Filters
        filtered_df = df_fused.copy()
        if search_query:
            filtered_df = filtered_df[filtered_df['player'].astype(str).str.contains(search_query, case=False, na=False)]
        if selected_team != "All Teams":
            filtered_df = filtered_df[filtered_df['team'] == selected_team]
        if selected_role != "All Roles":
            filtered_df = filtered_df[filtered_df['role'] == selected_role]

        # Formatted Interactive Table Display
        st.markdown("##### 📋 Fused Telemetry Records")
        
        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "player": st.column_config.TextColumn("Player Name", width="medium"),
                "team": st.column_config.TextColumn("Team", width="small"),
                "role": st.column_config.TextColumn("Role", width="small"),
                "runs": st.column_config.NumberColumn("Career Runs", format="%d"),
                "average": st.column_config.NumberColumn("Batting Avg", format="%.2f"),
                "strike_rate": st.column_config.NumberColumn("Strike Rate", format="%.2f"),
                "wickets": st.column_config.NumberColumn("Wickets", format="%d"),
                "economy": st.column_config.NumberColumn("Economy", format="%.2f"),
                "venue": st.column_config.TextColumn("Venue Stadium", width="medium"),
                "temperature": st.column_config.NumberColumn("Temp (°C)", format="%.1f°C"),
                "humidity": st.column_config.NumberColumn("Humidity (%)", format="%d%%"),
                "rain_probability": st.column_config.NumberColumn("Rain Prob", format="%.1f"),
                "news_sentiment": st.column_config.TextColumn("Media Sentiment"),
                "recent_form": st.column_config.TextColumn("Recent Scores")
            }
        )