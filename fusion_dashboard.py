import os
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# 1. Page Config & Dark Glassmorphism Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CricketAI - Master Telemetry Dashboard",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    /* Metric KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }
    .kpi-val {
        font-size: 28px;
        font-weight: 800;
        color: #38bdf8;
    }
    .kpi-lbl {
        font-size: 11px;
        font-weight: 600;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .header-banner {
        background: linear-gradient(90deg, #0f172a 0%, #1e1b4b 100%);
        border: 1px solid #312e81;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. Data Loading & Cleaning Function
# -----------------------------------------------------------------------------
EXCEL_PATH = os.path.join("data", "processed", "fused_cricket_data.xlsx")

@st.cache_data(ttl=60)
def load_fused_dataset():
    if not os.path.exists(EXCEL_PATH):
        return None
    try:
        df = pd.read_excel(EXCEL_PATH, sheet_name="Final Fusion")
        # Column names normalize karna
        df.columns = df.columns.astype(str).str.strip().str.lower()
        return df
    except Exception as e:
        st.error(f"Error loading excel file: {e}")
        return None

df = load_fused_dataset()

# Header Banner
st.markdown("""
<div class="header-banner">
    <h2 style="color: white; margin: 0;">🏏 Fused Telemetry Analytics Dashboard</h2>
    <p style="color: #a5b4fc; margin-top: 4px; font-size: 14px;">
        Unified Real-Time Overview: Baseline Player Stats, Weather Conditions, and Media Sentiment
    </p>
</div>
""", unsafe_allow_html=True)

if df is None or df.empty:
    st.error("⚠️ `fused_cricket_data.xlsx` dataset nahi mila. Kripya pehle Data Fusion pipeline run karein.")
else:
    # -----------------------------------------------------------------------------
    # 3. Top Level Summary KPIs
    # -----------------------------------------------------------------------------
    total_players = len(df)
    total_teams = df['team'].nunique() if 'team' in df.columns else 0
    avg_runs = df['runs'].mean() if 'runs' in df.columns else 0
    avg_humidity = df['humidity'].mean() if 'humidity' in df.columns else 0

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(f'<div class="kpi-card"><div class="kpi-lbl">Total Fused Players</div><div class="kpi-val">{total_players}</div></div>', unsafe_allow_html=True)
    with k2:
        st.markdown(f'<div class="kpi-card"><div class="kpi-lbl">Monitored Teams</div><div class="kpi-val">{total_teams}</div></div>', unsafe_allow_html=True)
    with k3:
        st.markdown(f'<div class="kpi-card"><div class="kpi-lbl">Avg Career Runs</div><div class="kpi-val">{avg_runs:.0f}</div></div>', unsafe_allow_html=True)
    with k4:
        st.markdown(f'<div class="kpi-card"><div class="kpi-lbl">Avg Venue Humidity</div><div class="kpi-val">{avg_humidity:.1f}%</div></div>', unsafe_allow_html=True)

    st.write("")
    st.write("")

    # -----------------------------------------------------------------------------
    # 4. Interactive Filters
    # -----------------------------------------------------------------------------
    f_col1, f_col2 = st.columns(2)
    with f_col1:
        teams = ["All Teams"] + list(df['team'].unique()) if 'team' in df.columns else ["All Teams"]
        selected_team = st.selectbox("Filter by Team:", teams)
    with f_col2:
        roles = ["All Roles"] + list(df['role'].unique()) if 'role' in df.columns else ["All Roles"]
        selected_role = st.selectbox("Filter by Role:", roles)

    filtered_df = df.copy()
    if selected_team != "All Teams":
        filtered_df = filtered_df[filtered_df['team'] == selected_team]
    if selected_role != "All Roles":
        filtered_df = filtered_df[filtered_df['role'] == selected_role]

    st.markdown("---")

    # -----------------------------------------------------------------------------
    # 5. Primary Charts Section (Row 1)
    # -----------------------------------------------------------------------------
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("🏏 Runs vs. Strike Rate Performance")
        if 'runs' in filtered_df.columns and 'strike_rate' in filtered_df.columns:
            fig_scatter = px.scatter(
                filtered_df,
                x="strike_rate",
                y="runs",
                size="average" if 'average' in filtered_df.columns else None,
                color="role" if 'role' in filtered_df.columns else None,
                hover_name="player" if 'player' in filtered_df.columns else None,
                labels={"strike_rate": "Strike Rate", "runs": "Career Runs"},
                template="plotly_dark"
            )
            fig_scatter.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_scatter, use_container_width=True)

    with c2:
        st.subheader("📰 Media Sentiment Distribution")
        if 'news_sentiment' in filtered_df.columns:
            sentiment_counts = filtered_df['news_sentiment'].value_counts().reset_index()
            sentiment_counts.columns = ['Sentiment', 'Count']
            
            fig_pie = px.pie(
                sentiment_counts,
                names="Sentiment",
                values="Count",
                hole=0.4,
                color_discrete_sequence=['#34d399', '#f43f5e', '#fbbf24', '#38bdf8'],
                template="plotly_dark"
            )
            fig_pie.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_pie, use_container_width=True)

    # -----------------------------------------------------------------------------
    # 6. Secondary Charts Section (Row 2)
    # -----------------------------------------------------------------------------
    c3, c4 = st.columns(2)

    with c3:
        st.subheader("⚾ Wickets vs. Economy Rate Analysis")
        if 'wickets' in filtered_df.columns and 'economy' in filtered_df.columns:
            fig_bar = px.bar(
                filtered_df.sort_values(by="wickets", ascending=False).head(10),
                x="player" if 'player' in filtered_df.columns else None,
                y="wickets",
                color="economy",
                color_continuous_scale="Viridis",
                labels={"wickets": "Wickets Taken", "player": "Player"},
                template="plotly_dark"
            )
            fig_bar.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_bar, use_container_width=True)

    with c4:
        st.subheader("🌦️ Venue Environmental Conditions")
        if 'venue' in filtered_df.columns and 'humidity' in filtered_df.columns:
            venue_df = filtered_df.groupby('venue')[['humidity', 'temperature']].mean().reset_index() if 'temperature' in filtered_df.columns else filtered_df.groupby('venue')['humidity'].mean().reset_index()
            
            fig_venue = px.bar(
                venue_df,
                x="venue",
                y="humidity",
                color="humidity",
                color_continuous_scale="Blues",
                labels={"humidity": "Avg Relative Humidity (%)", "venue": "Stadium"},
                template="plotly_dark"
            )
            fig_venue.update_layout(height=380, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_venue, use_container_width=True)

    # -----------------------------------------------------------------------------
    # 7. Master Data Table (Bottom Section)
    # -----------------------------------------------------------------------------
    st.markdown("---")
    st.subheader("📋 Complete Fused Dataset Table")
    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )