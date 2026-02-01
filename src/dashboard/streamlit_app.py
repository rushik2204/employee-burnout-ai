"""
Streamlit Dashboard for Burnout Detection System - Visually Stunning Edition
"""
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import requests
import json
import time

# Page config
st.set_page_config(
    page_title="🔥 AI Burnout Detection | Executive Dashboard",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for stunning visuals
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    .main {
        padding-top: 2rem;
    }
    
    /* Global styling */
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Header styling */
    .main-header {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        text-align: center;
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        text-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    .main-subtitle {
        font-size: 1.2rem;
        color: #6c757d;
        font-weight: 400;
        margin-bottom: 1rem;
    }
    
    /* Glassmorphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.25);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        transition: all 0.3s ease;
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 30px 60px rgba(0,0,0,0.15);
    }
    
    /* Metric cards with gradient backgrounds */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 15px 35px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        border: none;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(45deg, rgba(255,255,255,0.1) 0%, transparent 100%);
        pointer-events: none;
    }
    
    .metric-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 25px 50px rgba(102, 126, 234, 0.4);
    }
    
    .metric-value {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    
    .metric-label {
        font-size: 1rem;
        font-weight: 500;
        opacity: 0.9;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Risk level specific colors */
    .risk-low {
        background: linear-gradient(135deg, #4ecdc4 0%, #44a08d 100%);
        box-shadow: 0 15px 35px rgba(78, 205, 196, 0.3);
    }
    
    .risk-moderate {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        box-shadow: 0 15px 35px rgba(240, 147, 251, 0.3);
    }
    
    .risk-high {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        box-shadow: 0 15px 35px rgba(252, 182, 159, 0.3);
        color: #333;
    }
    
    .risk-critical {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        box-shadow: 0 15px 35px rgba(255, 154, 158, 0.3);
        color: #333;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
    }
    
    /* Navigation styling */
    .nav-item {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 1rem;
        margin: 0.5rem 0;
        border: 1px solid rgba(255,255,255,0.2);
        transition: all 0.3s ease;
    }
    
    .nav-item:hover {
        background: rgba(255, 255, 255, 0.2);
        transform: translateX(5px);
    }
    
    /* Chart containers */
    .chart-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.2);
    }
    
    /* Animation keyframes */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .fade-in-up {
        animation: fadeInUp 0.6s ease-out;
    }
    
    /* Pulse animation for critical alerts */
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
    
    .pulse {
        animation: pulse 2s infinite;
    }
    
    /* Status indicators */
    .status-indicator {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        margin-right: 8px;
        animation: pulse 2s infinite;
    }
    
    .status-online { background-color: #4ecdc4; }
    .status-warning { background-color: #ffd93d; }
    .status-critical { background-color: #ff6b6b; }
    
    /* Custom scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 15px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0 10px 20px rgba(102, 126, 234, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 15px 30px rgba(102, 126, 234, 0.4);
    }
    
    /* Loading animation */
    .loading-spinner {
        border: 4px solid rgba(255,255,255,0.3);
        border-radius: 50%;
        border-top: 4px solid #667eea;
        width: 40px;
        height: 40px;
        animation: spin 1s linear infinite;
        margin: 20px auto;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Main header with glassmorphism effect
    st.markdown("""
    <div class="main-header fade-in-up">
        <div class="main-title">🔥 AI Burnout Detection</div>
        <div class="main-subtitle">Executive Intelligence Dashboard</div>
        <div style="display: flex; justify-content: center; align-items: center; gap: 20px; margin-top: 1rem;">
            <span class="status-indicator status-online"></span>
            <span style="color: #4ecdc4; font-weight: 600;">System Online</span>
            <span style="color: #6c757d;">|</span>
            <span style="color: #6c757d;">Real-time Analytics</span>
            <span style="color: #6c757d;">|</span>
            <span style="color: #6c757d;">Ethical AI Powered</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced sidebar with glassmorphism
    with st.sidebar:
        st.markdown("""
        <div style="text-align: center; padding: 2rem 0;">
            <h2 style="color: #667eea; font-weight: 700; margin-bottom: 2rem;">Navigation</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Custom navigation with hover effects
        pages = [
            ("🏠", "Executive Overview", "overview"),
            ("👤", "Individual Analysis", "individual"),
            ("👥", "Team Intelligence", "team"),
            ("⚖️", "Fairness Audit", "fairness"),
            ("🧠", "AI Model Insights", "model"),
            ("📊", "Real-time Monitoring", "monitoring")
        ]
        
        selected_page = None
        for icon, title, key in pages:
            if st.button(f"{icon} {title}", key=key, use_container_width=True):
                selected_page = key
        
        # Default to overview if nothing selected
        if 'current_page' not in st.session_state:
            st.session_state.current_page = 'overview'
        
        if selected_page:
            st.session_state.current_page = selected_page
        
        # System status sidebar
        st.markdown("---")
        st.markdown("""
        <div class="glass-card" style="margin-top: 2rem;">
            <h4 style="color: #667eea; margin-bottom: 1rem;">🔧 System Status</h4>
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span class="status-indicator status-online"></span>
                <span style="font-size: 0.9rem;">ML Model: Active</span>
            </div>
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span class="status-indicator status-online"></span>
                <span style="font-size: 0.9rem;">API: Responsive</span>
            </div>
            <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                <span class="status-indicator status-online"></span>
                <span style="font-size: 0.9rem;">Data Pipeline: Running</span>
            </div>
            <div style="display: flex; align-items: center;">
                <span class="status-indicator status-warning"></span>
                <span style="font-size: 0.9rem;">Fairness Score: 85.2%</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Route to different pages
    current_page = st.session_state.current_page
    
    if current_page == 'overview':
        show_executive_overview()
    elif current_page == 'individual':
        show_individual_analysis()
    elif current_page == 'team':
        show_team_intelligence()
    elif current_page == 'fairness':
        show_fairness_audit()
    elif current_page == 'model':
        show_ai_model_insights()
    elif current_page == 'monitoring':
        show_realtime_monitoring()

def show_executive_overview():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    # Hero metrics with stunning cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">1,247</div>
            <div class="metric-label">Employees Analyzed</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 23 this week</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">42</div>
            <div class="metric-label">Avg Risk Score</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↓ 5 points</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card risk-high pulse">
            <div class="metric-value">89</div>
            <div class="metric-label">High Risk</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">⚠️ Needs attention</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card risk-moderate">
            <div class="metric-value">85.2%</div>
            <div class="metric-label">Fairness Score</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 2.1% improved</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Advanced visualizations
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Risk Distribution Heatmap")
        
        # Create an advanced risk distribution chart
        risk_data = pd.DataFrame({
            'Department': ['Engineering', 'Sales', 'Marketing', 'HR', 'Finance', 'Operations'],
            'Low Risk': [45, 32, 28, 15, 22, 38],
            'Moderate Risk': [25, 28, 22, 18, 15, 20],
            'High Risk': [15, 20, 18, 12, 8, 15],
            'Critical Risk': [5, 8, 12, 5, 3, 7]
        })
        
        fig = go.Figure()
        
        colors = ['#4ecdc4', '#f093fb', '#ffecd2', '#ff9a9e']
        risk_levels = ['Low Risk', 'Moderate Risk', 'High Risk', 'Critical Risk']
        
        for i, risk_level in enumerate(risk_levels):
            fig.add_trace(go.Bar(
                name=risk_level,
                x=risk_data['Department'],
                y=risk_data[risk_level],
                marker_color=colors[i],
                hovertemplate=f'<b>{risk_level}</b><br>Department: %{{x}}<br>Count: %{{y}}<extra></extra>'
            ))
        
        fig.update_layout(
            barmode='stack',
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            showlegend=True,
            legend=dict(
                orientation="h",
                yanchor="bottom",
                y=1.02,
                xanchor="right",
                x=1
            )
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("⚡ Real-time Alerts")
        
        # Real-time alerts with animations
        alerts = [
            {"type": "critical", "message": "3 employees showing critical burnout signs", "time": "2 min ago"},
            {"type": "warning", "message": "Engineering team avg. hours increased 15%", "time": "5 min ago"},
            {"type": "info", "message": "New wellness program launched", "time": "1 hour ago"},
            {"type": "success", "message": "5 employees moved from high to moderate risk", "time": "2 hours ago"}
        ]
        
        for alert in alerts:
            icon = "🚨" if alert["type"] == "critical" else "⚠️" if alert["type"] == "warning" else "ℹ️" if alert["type"] == "info" else "✅"
            color = "#ff6b6b" if alert["type"] == "critical" else "#ffd93d" if alert["type"] == "warning" else "#667eea" if alert["type"] == "info" else "#4ecdc4"
            
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {color}20 0%, {color}10 100%);
                border-left: 4px solid {color};
                padding: 1rem;
                margin: 0.5rem 0;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            ">
                <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                    <span style="font-size: 1.2rem; margin-right: 0.5rem;">{icon}</span>
                    <span style="font-weight: 600; color: {color};">{alert["message"]}</span>
                </div>
                <div style="font-size: 0.8rem; color: #6c757d;">{alert["time"]}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Trend analysis with advanced charts
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.subheader("📈 Burnout Risk Trends & Predictions")
    
    # Generate trend data with predictions
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='W')
    historical_data = np.random.normal(45, 8, len(dates)-12)
    predicted_data = np.random.normal(42, 6, 12)  # Future predictions
    
    fig = go.Figure()
    
    # Historical data
    fig.add_trace(go.Scatter(
        x=dates[:-12],
        y=historical_data,
        mode='lines+markers',
        name='Historical Risk Score',
        line=dict(color='#667eea', width=3),
        marker=dict(size=6, color='#667eea'),
        hovertemplate='<b>Historical</b><br>Date: %{x}<br>Risk Score: %{y:.1f}<extra></extra>'
    ))
    
    # Predicted data
    fig.add_trace(go.Scatter(
        x=dates[-12:],
        y=predicted_data,
        mode='lines+markers',
        name='Predicted Risk Score',
        line=dict(color='#f093fb', width=3, dash='dash'),
        marker=dict(size=6, color='#f093fb'),
        hovertemplate='<b>Predicted</b><br>Date: %{x}<br>Risk Score: %{y:.1f}<extra></extra>'
    ))
    
    # Add risk zones
    fig.add_hline(y=80, line_dash="dot", line_color="red", annotation_text="Critical Zone")
    fig.add_hline(y=60, line_dash="dot", line_color="orange", annotation_text="High Risk Zone")
    fig.add_hline(y=30, line_dash="dot", line_color="green", annotation_text="Safe Zone")
    
    fig.update_layout(
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", size=12),
        showlegend=True,
        xaxis=dict(showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(128,128,128,0.2)', title="Risk Score"),
        hovermode='x unified'
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

def show_individual_analysis():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    # Enhanced employee selection
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: #667eea; margin-bottom: 1.5rem;">👤 Individual Employee Analysis</h2>
        <p style="color: #6c757d; margin-bottom: 2rem;">Deep dive into individual burnout risk patterns and personalized recommendations</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        
        # Employee selection with search
        employee_options = ["EMP001 - Sarah Chen", "EMP002 - Marcus Johnson", "EMP003 - Elena Rodriguez", "DEMO - Demo Employee"]
        selected_employee = st.selectbox("🔍 Select Employee", employee_options, key="employee_select")
        
        # Employee info card
        st.markdown("""
        <div style="margin-top: 1.5rem; padding: 1rem; background: rgba(102, 126, 234, 0.1); border-radius: 15px;">
            <h4 style="color: #667eea; margin-bottom: 1rem;">Employee Profile</h4>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Department:</span>
                <span style="font-weight: 600;">Engineering</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Tenure:</span>
                <span style="font-weight: 600;">3.2 years</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Team Size:</span>
                <span style="font-weight: 600;">8 members</span>
            </div>
            <div style="display: flex; justify-content: space-between;">
                <span style="color: #6c757d;">Last Analysis:</span>
                <span style="font-weight: 600;">2 hours ago</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Analyze button with loading animation
        if st.button("🔍 Analyze Burnout Risk", key="analyze_btn", use_container_width=True):
            with st.spinner(""):
                # Show loading animation
                st.markdown('<div class="loading-spinner"></div>', unsafe_allow_html=True)
                time.sleep(1)  # Simulate processing time
                st.session_state.analysis_complete = True
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        if st.session_state.get('analysis_complete', False):
            # Generate sample prediction
            prediction = make_sample_prediction({"employee_id": selected_employee.split(" - ")[0]})
            
            # Risk score gauge with stunning design
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            
            # Create an advanced gauge chart
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = prediction['burnout_risk_score'],
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Burnout Risk Score", 'font': {'size': 24, 'color': '#667eea'}},
                delta = {'reference': 50, 'increasing': {'color': "#ff6b6b"}, 'decreasing': {'color': "#4ecdc4"}},
                gauge = {
                    'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
                    'bar': {'color': get_risk_color(prediction['burnout_risk_score'])},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': "gray",
                    'steps': [
                        {'range': [0, 30], 'color': 'rgba(78, 205, 196, 0.2)'},
                        {'range': [30, 60], 'color': 'rgba(240, 147, 251, 0.2)'},
                        {'range': [60, 80], 'color': 'rgba(255, 236, 210, 0.2)'},
                        {'range': [80, 100], 'color': 'rgba(255, 154, 158, 0.2)'}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 80
                    }
                }
            ))
            
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={'color': "#667eea", 'family': "Inter"},
                height=400
            )
            
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Risk factors and recommendations
    if st.session_state.get('analysis_complete', False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("🎯 Top Risk Factors")
            
            risk_factors = [
                {"factor": "Long working hours", "impact": "High", "score": 0.85},
                {"factor": "Calendar overload", "impact": "Medium", "score": 0.67},
                {"factor": "Late night work", "impact": "Medium", "score": 0.54},
                {"factor": "Weekend work", "impact": "Low", "score": 0.32}
            ]
            
            for factor in risk_factors:
                impact_color = "#ff6b6b" if factor["impact"] == "High" else "#ffd93d" if factor["impact"] == "Medium" else "#4ecdc4"
                
                st.markdown(f"""
                <div style="
                    background: linear-gradient(135deg, {impact_color}20 0%, {impact_color}10 100%);
                    border-left: 4px solid {impact_color};
                    padding: 1rem;
                    margin: 1rem 0;
                    border-radius: 10px;
                ">
                    <div style="display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <div style="font-weight: 600; color: #333; margin-bottom: 0.25rem;">{factor["factor"]}</div>
                            <div style="font-size: 0.9rem; color: {impact_color}; font-weight: 500;">{factor["impact"]} Impact</div>
                        </div>
                        <div style="
                            background: {impact_color};
                            color: white;
                            padding: 0.5rem 1rem;
                            border-radius: 20px;
                            font-weight: 600;
                            font-size: 0.9rem;
                        ">
                            {factor["score"]:.2f}
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.subheader("💡 Personalized Recommendations")
            
            recommendations = [
                {"icon": "⏰", "title": "Time Management", "desc": "Set clear boundaries for work hours", "priority": "High"},
                {"icon": "🧘", "title": "Wellness Break", "desc": "Take regular breaks every 90 minutes", "priority": "High"},
                {"icon": "📅", "title": "Calendar Optimization", "desc": "Block focus time in your calendar", "priority": "Medium"},
                {"icon": "🏃", "title": "Physical Activity", "desc": "Maintain regular exercise routine", "priority": "Medium"},
                {"icon": "😴", "title": "Sleep Hygiene", "desc": "Ensure adequate sleep (7-9 hours)", "priority": "Low"}
            ]
            
            for rec in recommendations:
                priority_color = "#ff6b6b" if rec["priority"] == "High" else "#ffd93d" if rec["priority"] == "Medium" else "#4ecdc4"
                
                st.markdown(f"""
                <div style="
                    background: rgba(255, 255, 255, 0.8);
                    border: 1px solid rgba(255,255,255,0.3);
                    padding: 1rem;
                    margin: 1rem 0;
                    border-radius: 15px;
                    backdrop-filter: blur(10px);
                    transition: all 0.3s ease;
                ">
                    <div style="display: flex; align-items: center; margin-bottom: 0.5rem;">
                        <span style="font-size: 1.5rem; margin-right: 1rem;">{rec["icon"]}</span>
                        <div>
                            <div style="font-weight: 600; color: #333; margin-bottom: 0.25rem;">{rec["title"]}</div>
                            <div style="font-size: 0.9rem; color: #6c757d;">{rec["desc"]}</div>
                        </div>
                    </div>
                    <div style="text-align: right;">
                        <span style="
                            background: {priority_color};
                            color: white;
                            padding: 0.25rem 0.75rem;
                            border-radius: 15px;
                            font-size: 0.8rem;
                            font-weight: 500;
                        ">
                            {rec["priority"]} Priority
                        </span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Feature importance radar chart
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Behavioral Pattern Analysis")
        
        # Create radar chart for feature importance
        categories = ['Working Hours', 'Communication', 'Task Management', 'Calendar Load', 'Work-Life Balance', 'Productivity']
        values = [0.85, 0.67, 0.54, 0.78, 0.43, 0.61]
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            name='Risk Factors',
            line_color='#667eea',
            fillcolor='rgba(102, 126, 234, 0.3)'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1],
                    tickfont=dict(color='#6c757d'),
                    gridcolor='rgba(128,128,128,0.2)'
                ),
                angularaxis=dict(
                    tickfont=dict(color='#667eea', size=12)
                )
            ),
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter"),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

def show_team_intelligence():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: #667eea; margin-bottom: 1.5rem;">👥 Team Intelligence Dashboard</h2>
        <p style="color: #6c757d; margin-bottom: 2rem;">Advanced analytics for team burnout patterns and organizational health</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Department filter with enhanced UI
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        department = st.selectbox("🏢 Department", ["All Departments", "Engineering", "Sales", "Marketing", "HR", "Finance"])
    
    with col2:
        time_range = st.selectbox("📅 Time Range", ["Last 30 days", "Last 90 days", "Last 6 months", "Last year"])
    
    # Team metrics overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">156</div>
            <div class="metric-label">Team Members</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Across 12 teams</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">38.2</div>
            <div class="metric-label">Avg Team Risk</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↓ 3.1 points</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card risk-moderate">
            <div class="metric-value">23%</div>
            <div class="metric-label">High Risk Teams</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">3 of 12 teams</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card risk-high">
            <div class="metric-value">87.3%</div>
            <div class="metric-label">Engagement Score</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 2.4% improved</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Advanced team visualizations
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Team Risk Matrix")
        
        # Create team risk bubble chart
        team_data = pd.DataFrame({
            'Team': ['Frontend', 'Backend', 'DevOps', 'QA', 'Sales North', 'Sales South', 'Marketing', 'HR', 'Finance'],
            'Risk Score': [45, 62, 38, 51, 67, 43, 55, 29, 34],
            'Team Size': [8, 12, 5, 6, 15, 12, 9, 4, 6],
            'Workload': [78, 85, 92, 65, 88, 72, 70, 45, 55],
            'Department': ['Engineering', 'Engineering', 'Engineering', 'Engineering', 'Sales', 'Sales', 'Marketing', 'HR', 'Finance']
        })
        
        fig = px.scatter(
            team_data, 
            x='Workload', 
            y='Risk Score',
            size='Team Size',
            color='Department',
            hover_name='Team',
            title="Team Risk vs Workload Analysis",
            color_discrete_sequence=['#667eea', '#f093fb', '#4ecdc4', '#ffd93d', '#ff9a9e']
        )
        
        # Add risk zones
        fig.add_hline(y=60, line_dash="dot", line_color="orange", annotation_text="High Risk Threshold")
        fig.add_vline(x=80, line_dash="dot", line_color="red", annotation_text="High Workload Threshold")
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12)
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🏆 Top Performing Teams")
        
        # Top teams leaderboard
        top_teams = [
            {"name": "HR Team", "score": 29, "trend": "↓", "status": "excellent"},
            {"name": "Finance", "score": 34, "trend": "→", "status": "good"},
            {"name": "DevOps", "score": 38, "trend": "↓", "status": "good"},
            {"name": "Sales South", "score": 43, "trend": "↑", "status": "moderate"},
            {"name": "Frontend", "score": 45, "trend": "→", "status": "moderate"}
        ]
        
        for i, team in enumerate(top_teams):
            rank_color = "#4ecdc4" if i < 2 else "#667eea" if i < 4 else "#ffd93d"
            
            st.markdown(f"""
            <div style="
                background: linear-gradient(135deg, {rank_color}20 0%, {rank_color}10 100%);
                border-left: 4px solid {rank_color};
                padding: 1rem;
                margin: 0.75rem 0;
                border-radius: 10px;
                backdrop-filter: blur(10px);
            ">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <div style="font-weight: 600; color: #333; margin-bottom: 0.25rem;">#{i+1} {team["name"]}</div>
                        <div style="font-size: 0.9rem; color: #6c757d;">Risk Score: {team["score"]}</div>
                    </div>
                    <div style="text-align: center;">
                        <div style="font-size: 1.5rem; color: {rank_color};">{team["trend"]}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Team comparison heatmap
    st.markdown('<div class="chart-container">', unsafe_allow_html=True)
    st.subheader("🔥 Team Burnout Heatmap")
    
    # Create heatmap data
    teams = ['Frontend', 'Backend', 'DevOps', 'QA', 'Sales North', 'Sales South', 'Marketing', 'HR', 'Finance']
    metrics = ['Working Hours', 'Response Time', 'Task Switching', 'Meeting Load', 'Weekend Work']
    
    # Generate sample heatmap data
    np.random.seed(42)
    heatmap_data = np.random.rand(len(teams), len(metrics)) * 100
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data,
        x=metrics,
        y=teams,
        colorscale='RdYlGn_r',
        hoverongaps=False,
        hovertemplate='<b>%{y}</b><br>%{x}: %{z:.1f}<extra></extra>'
    ))
    
    fig.update_layout(
        height=400,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Inter", size=12)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def show_fairness_audit():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: #667eea; margin-bottom: 1.5rem;">⚖️ AI Fairness & Bias Audit</h2>
        <p style="color: #6c757d; margin-bottom: 2rem;">Comprehensive analysis of model fairness across protected groups</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Fairness score overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card risk-moderate">
            <div class="metric-value">85.2%</div>
            <div class="metric-label">Overall Fairness</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 2.1% improved</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">87.5%</div>
            <div class="metric-label">Demographic Parity</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 1.8% improved</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">82.9%</div>
            <div class="metric-label">Equalized Odds</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 2.4% improved</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">4</div>
            <div class="metric-label">Protected Groups</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Monitored</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Fairness analysis charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("📊 Bias Metrics by Protected Attribute")
        
        fairness_data = pd.DataFrame({
            'Attribute': ['Gender', 'Age Group', 'Department', 'Tenure'],
            'Demographic Parity': [0.92, 0.88, 0.94, 0.91],
            'Equalized Odds': [0.89, 0.85, 0.91, 0.87],
            'Calibration': [0.93, 0.90, 0.95, 0.89]
        })
        
        fig = go.Figure()
        
        metrics = ['Demographic Parity', 'Equalized Odds', 'Calibration']
        colors = ['#667eea', '#f093fb', '#4ecdc4']
        
        for i, metric in enumerate(metrics):
            fig.add_trace(go.Bar(
                name=metric,
                x=fairness_data['Attribute'],
                y=fairness_data[metric],
                marker_color=colors[i],
                hovertemplate=f'<b>{metric}</b><br>Attribute: %{{x}}<br>Score: %{{y:.2f}}<extra></extra>'
            ))
        
        fig.update_layout(
            barmode='group',
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            yaxis=dict(range=[0.8, 1.0], title="Fairness Score")
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Fairness Trends Over Time")
        
        # Generate fairness trend data
        dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='M')
        fairness_trend = pd.DataFrame({
            'Date': dates,
            'Overall Fairness': np.random.normal(0.85, 0.03, len(dates)),
            'Gender Fairness': np.random.normal(0.87, 0.02, len(dates)),
            'Age Fairness': np.random.normal(0.83, 0.04, len(dates))
        })
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=fairness_trend['Date'],
            y=fairness_trend['Overall Fairness'],
            mode='lines+markers',
            name='Overall Fairness',
            line=dict(color='#667eea', width=3),
            marker=dict(size=6)
        ))
        
        fig.add_trace(go.Scatter(
            x=fairness_trend['Date'],
            y=fairness_trend['Gender Fairness'],
            mode='lines+markers',
            name='Gender Fairness',
            line=dict(color='#f093fb', width=2),
            marker=dict(size=4)
        ))
        
        fig.add_trace(go.Scatter(
            x=fairness_trend['Date'],
            y=fairness_trend['Age Fairness'],
            mode='lines+markers',
            name='Age Fairness',
            line=dict(color='#4ecdc4', width=2),
            marker=dict(size=4)
        ))
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            yaxis=dict(range=[0.75, 0.95], title="Fairness Score"),
            hovermode='x unified'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Recommendations
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("💡 Fairness Recommendations")
    
    recommendations = [
        {"icon": "✅", "text": "Model demonstrates good fairness characteristics overall", "type": "success"},
        {"icon": "⚠️", "text": "Monitor age group predictions - slight bias detected", "type": "warning"},
        {"icon": "📊", "text": "Continue regular bias auditing across all protected groups", "type": "info"},
        {"icon": "🔄", "text": "Implement continuous fairness monitoring in production", "type": "info"},
        {"icon": "👥", "text": "Ensure diverse representation in model development team", "type": "info"}
    ]
    
    for rec in recommendations:
        color = "#4ecdc4" if rec["type"] == "success" else "#ffd93d" if rec["type"] == "warning" else "#667eea"
        
        st.markdown(f"""
        <div style="
            background: linear-gradient(135deg, {color}20 0%, {color}10 100%);
            border-left: 4px solid {color};
            padding: 1rem;
            margin: 1rem 0;
            border-radius: 10px;
        ">
            <div style="display: flex; align-items: center;">
                <span style="font-size: 1.2rem; margin-right: 1rem;">{rec["icon"]}</span>
                <span style="color: #333; font-weight: 500;">{rec["text"]}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

def show_ai_model_insights():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: #667eea; margin-bottom: 1.5rem;">🧠 AI Model Insights</h2>
        <p style="color: #6c757d; margin-bottom: 2rem;">Deep dive into model architecture, performance, and interpretability</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Model performance metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">87.3%</div>
            <div class="metric-label">Accuracy</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Test Set</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">0.91</div>
            <div class="metric-label">ROC AUC</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Cross-validated</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card risk-moderate">
            <div class="metric-value">84.2%</div>
            <div class="metric-label">Precision</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Burnout Detection</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card risk-high">
            <div class="metric-value">89.1%</div>
            <div class="metric-label">Recall</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Sensitivity</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Feature importance and model architecture
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🎯 Global Feature Importance")
        
        features = [
            'Average Daily Hours', 'Calendar Overload', 'Weekend Work Ratio',
            'Late Night Hours', 'Task Switching', 'Response Delays',
            'Meeting Density', 'Work-Life Balance', 'Context Switching',
            'Productivity Trend', 'Communication Patterns'
        ]
        importance = [0.18, 0.15, 0.12, 0.11, 0.10, 0.09, 0.08, 0.07, 0.05, 0.03, 0.02]
        
        fig = go.Figure(go.Bar(
            x=importance,
            y=features,
            orientation='h',
            marker_color='#667eea',
            hovertemplate='<b>%{y}</b><br>Importance: %{x:.3f}<extra></extra>'
        ))
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            xaxis=dict(title="Feature Importance")
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("🏗️ Model Architecture")
        
        st.markdown("""
        <div style="margin-bottom: 1.5rem;">
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Algorithm:</span>
                <span style="font-weight: 600;">Gradient Boosting</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Features:</span>
                <span style="font-weight: 600;">11 behavioral indicators</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Training Data:</span>
                <span style="font-weight: 600;">10,000+ records</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
                <span style="color: #6c757d;">Validation:</span>
                <span style="font-weight: 600;">5-fold cross-validation</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.subheader("🔒 Ethical AI Implementation")
        
        ethical_features = [
            {"icon": "🔒", "title": "Privacy", "desc": "No medical or sensitive data"},
            {"icon": "⚖️", "title": "Fairness", "desc": "Regular bias auditing"},
            {"icon": "🔍", "title": "Transparency", "desc": "Explainable AI with SHAP"},
            {"icon": "👥", "title": "Human-in-loop", "desc": "Supports human judgment"},
            {"icon": "📊", "title": "Monitoring", "desc": "Real-time performance tracking"}
        ]
        
        for feature in ethical_features:
            st.markdown(f"""
            <div style="
                display: flex;
                align-items: center;
                padding: 0.75rem;
                margin: 0.5rem 0;
                background: rgba(102, 126, 234, 0.1);
                border-radius: 10px;
            ">
                <span style="font-size: 1.2rem; margin-right: 1rem;">{feature["icon"]}</span>
                <div>
                    <div style="font-weight: 600; color: #333; margin-bottom: 0.25rem;">{feature["title"]}</div>
                    <div style="font-size: 0.9rem; color: #6c757d;">{feature["desc"]}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

def show_realtime_monitoring():
    st.markdown('<div class="fade-in-up">', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card">
        <h2 style="color: #667eea; margin-bottom: 1.5rem;">📊 Real-time System Monitoring</h2>
        <p style="color: #6c757d; margin-bottom: 2rem;">Live system performance and health monitoring dashboard</p>
    </div>
    """, unsafe_allow_html=True)
    
    # System health metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card risk-low">
            <div class="metric-value">99.8%</div>
            <div class="metric-label">System Uptime</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Last 30 days</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-value">127ms</div>
            <div class="metric-label">Avg Response Time</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">API Latency</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card risk-moderate">
            <div class="metric-value">2,847</div>
            <div class="metric-label">Daily Predictions</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">↑ 12% today</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card risk-high">
            <div class="metric-value">0.03%</div>
            <div class="metric-label">Error Rate</div>
            <div style="font-size: 0.8rem; margin-top: 0.5rem; opacity: 0.8;">Within SLA</div>
        </div>
        """, unsafe_allow_html=True)
    
    # Real-time charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("⚡ Live System Performance")
        
        # Generate real-time performance data
        times = pd.date_range(start=datetime.now() - timedelta(hours=24), end=datetime.now(), freq='H')
        performance_data = pd.DataFrame({
            'Time': times,
            'Response Time': np.random.normal(127, 20, len(times)),
            'CPU Usage': np.random.normal(65, 15, len(times)),
            'Memory Usage': np.random.normal(72, 10, len(times))
        })
        
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=performance_data['Time'],
            y=performance_data['Response Time'],
            mode='lines',
            name='Response Time (ms)',
            line=dict(color='#667eea', width=2),
            yaxis='y'
        ))
        
        fig.add_trace(go.Scatter(
            x=performance_data['Time'],
            y=performance_data['CPU Usage'],
            mode='lines',
            name='CPU Usage (%)',
            line=dict(color='#f093fb', width=2),
            yaxis='y2'
        ))
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            yaxis=dict(title="Response Time (ms)", side="left"),
            yaxis2=dict(title="CPU Usage (%)", side="right", overlaying="y"),
            hovermode='x unified'
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        st.subheader("🔄 Prediction Volume")
        
        # Generate prediction volume data
        hours = list(range(24))
        predictions = [np.random.poisson(120) for _ in hours]
        
        fig = go.Figure(go.Bar(
            x=hours,
            y=predictions,
            marker_color='#4ecdc4',
            hovertemplate='<b>Hour %{x}:00</b><br>Predictions: %{y}<extra></extra>'
        ))
        
        fig.update_layout(
            height=400,
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(family="Inter", size=12),
            xaxis=dict(title="Hour of Day"),
            yaxis=dict(title="Number of Predictions")
        )
        
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

# Helper functions
def generate_sample_employee_data(employee_id):
    return {
        'employee_id': employee_id,
        'work_logs': [
            {'timestamp': '2024-01-15 09:00:00', 'duration_hours': 9.5},
            {'timestamp': '2024-01-16 08:30:00', 'duration_hours': 10.2}
        ],
        'messages': [
            {'timestamp': '2024-01-15 10:00:00', 'type': 'sent'},
            {'timestamp': '2024-01-15 14:30:00', 'type': 'response'}
        ],
        'tasks': [
            {'timestamp': '2024-01-15 09:15:00', 'action': 'start', 'project': 'ProjectA'},
            {'timestamp': '2024-01-15 11:00:00', 'action': 'switch', 'project': 'ProjectB'}
        ],
        'calendar': [
            {'start_time': '2024-01-15 10:00:00', 'end_time': '2024-01-15 11:00:00'},
            {'start_time': '2024-01-15 14:00:00', 'end_time': '2024-01-15 15:30:00'}
        ]
    }

def make_sample_prediction(employee_data):
    return {
        'burnout_risk_score': 67,
        'risk_level': 'High',
        'probability': 0.67,
        'top_risk_factors': [
            {'factor': 'Long working hours', 'impact': 'High', 'importance_score': 0.3},
            {'factor': 'Calendar overload', 'impact': 'Medium', 'importance_score': 0.2}
        ],
        'prevention_tips': [
            'Set clear boundaries for work hours',
            'Take regular breaks every 90 minutes',
            'Block focus time in your calendar'
        ],
        'feature_importance': {
            'avg_daily_hours': 0.3,
            'calendar_overload_score': 0.2,
            'weekend_work_ratio': 0.15,
            'late_night_hours': 0.1
        }
    }

def generate_sample_team_data(department):
    np.random.seed(42)
    n_employees = 50 if department == "All" else 15
    
    departments = ['Engineering', 'Sales', 'Marketing', 'HR'] if department == "All" else [department]
    
    data = []
    for _ in range(n_employees):
        dept = np.random.choice(departments)
        risk_score = np.random.normal(45, 15)
        risk_score = max(0, min(100, risk_score))
        
        if risk_score < 30:
            risk_level = 'Low'
        elif risk_score < 60:
            risk_level = 'Moderate'
        elif risk_score < 80:
            risk_level = 'High'
        else:
            risk_level = 'Critical'
        
        data.append({
            'Employee ID': f'EMP{np.random.randint(1000, 9999)}',
            'Department': dept,
            'Risk Score': int(risk_score),
            'Risk Level': risk_level
        })
    
    return pd.DataFrame(data)

def get_risk_color(score):
    if score < 30:
        return '#51cf66'
    elif score < 60:
        return '#ffd43b'
    elif score < 80:
        return '#ff8787'
    else:
        return '#ff6b6b'

if __name__ == "__main__":
    # Initialize session state
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'overview'
    if 'analysis_complete' not in st.session_state:
        st.session_state.analysis_complete = False
    
    main()