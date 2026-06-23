import streamlit as st
from utils import load_css
import requests
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import numpy as np

# ✅ MUST BE FIRST
st.set_page_config(
    page_title="AI Pricing Dashboard", 
    layout="wide",
    page_icon="🧠",
    initial_sidebar_state="expanded"
)

# 🎨 Load CSS
load_css()

# 🔐 Session init
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = "Guest"

if "predictions_history" not in st.session_state:
    st.session_state.predictions_history = []

# 🎯 SIDEBAR - Enhanced Navigation
st.sidebar.markdown("""
<div style="text-align: center; padding: 20px 0;">
    <h2 style="margin: 0;">⚡ AI Pricing Hub</h2>
    <p style="margin: 0; opacity: 0.8;">Intelligent Pricing Solutions</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

if not st.session_state.logged_in:
    menu = st.sidebar.radio("📌 Navigation", ["🏠 Dashboard", "🔐 Login"], index=0)
else:
    menu = st.sidebar.radio(
        "📌 Navigation",
        ["🏠 Dashboard", "🎯 Predict", "📊 Analytics", "📜 History", "💬 AI Chatbot", "🚪 Logout"],
        index=0
    )

# User info when logged in
if st.session_state.logged_in:
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
    <div style="background: rgba(255,255,255,0.2); padding: 15px; border-radius: 15px; text-align: center;">
        <div style="font-size: 2rem;">👤</div>
        <div><strong>{st.session_state.user}</strong></div>
        <div style="font-size: 0.8rem; opacity: 0.7;">Premium User</div>
    </div>
    """, unsafe_allow_html=True)

# ================= DASHBOARD ================= #
if menu == "🏠 Dashboard":

    # Hero Section
    st.markdown("""
    <div class="hero-card">
        <h1 style="color: #2d2418;">🧠 AI Dynamic Pricing Dashboard</h1>
        <p style="font-size: 1.2rem; margin-top: 10px;">Intelligent pricing optimization powered by machine learning</p>
        <p style="margin-top: 20px;">✨ Real-time insights | Predictive Analytics | Smart Recommendations ✨</p>
    </div>
    """, unsafe_allow_html=True)

    # 🔓 BEFORE LOGIN
    if not st.session_state.logged_in:

        st.markdown("## ✨ Key Features")

        col1, col2, col3, col4 = st.columns(4)

        col1.markdown("""
        <div class="card">
            <div style="font-size: 3rem;">💰</div>
            <h3>Dynamic Pricing</h3>
            <p>AI-powered price optimization based on demand, competition, and market trends</p>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown("""
        <div class="card">
            <div style="font-size: 3rem;">📊</div>
            <h3>Advanced Analytics</h3>
            <p>Real-time visual insights with interactive dashboards and trend analysis</p>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown("""
        <div class="card">
            <div style="font-size: 3rem;">🤖</div>
            <h3>AI Assistant</h3>
            <p>Smart pricing recommendations and business insights chatbot</p>
        </div>
        """, unsafe_allow_html=True)

        col4.markdown("""
        <div class="card">
            <div style="font-size: 3rem;">📈</div>
            <h3>Profit Maximizer</h3>
            <p>Optimize margins with ML-driven pricing strategies</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div class="ai-box" style="text-align: center;">
                <h3>🔐 Ready to optimize your pricing?</h3>
                <p style="margin: 15px 0;">Login to unlock full features including predictions, analytics, and AI chatbot</p>
                <div class="stButton" style="text-align: center;">
                    <button style="background: linear-gradient(95deg, #ff9f6e, #ffb86b); padding: 12px 40px;">
                        Get Started →
                    </button>
                </div>
            </div>
            """, unsafe_allow_html=True)

    # 🔐 AFTER LOGIN - Professional Dashboard
    else:

        st.success(f"👋 Welcome back, **{st.session_state.user}**! Here's your pricing intelligence dashboard")

        # Professional KPI Cards
        try:
            stats = requests.get("http://127.0.0.1:5000/analytics/").json()
            
            # Create professional metric cards
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown("""
                <div style="background: linear-gradient(135deg, #fff5ea, #ffe8f0); padding: 20px; border-radius: 20px; text-align: center;">
                    <div style="font-size: 2rem;">💰</div>
                    <div style="font-size: 1.8rem; font-weight: bold;">{}</div>
                    <div style="font-size: 0.9rem; opacity: 0.7;">Total Predictions</div>
                    <div style="margin-top: 10px; color: #10b981;">↑ 12% this week</div>
                </div>
                """.format(stats.get("total", 0)), unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div style="background: linear-gradient(135deg, #fff5ea, #ffe8f0); padding: 20px; border-radius: 20px; text-align: center;">
                    <div style="font-size: 2rem;">📊</div>
                    <div style="font-size: 1.8rem; font-weight: bold;">₹{}</div>
                    <div style="font-size: 0.9rem; opacity: 0.7;">Average Profit</div>
                    <div style="margin-top: 10px; color: #10b981;">↑ 8.3% increase</div>
                </div>
                """.format(round(stats.get("avg_profit", 0), 2)), unsafe_allow_html=True)
            
            with col3:
                st.markdown("""
                <div style="background: linear-gradient(135deg, #fff5ea, #ffe8f0); padding: 20px; border-radius: 20px; text-align: center;">
                    <div style="font-size: 2rem;">🎯</div>
                    <div style="font-size: 1.8rem; font-weight: bold;">₹{}</div>
                    <div style="font-size: 0.9rem; opacity: 0.7;">Best Margin</div>
                    <div style="margin-top: 10px; color: #f59e0b;">Optimized</div>
                </div>
                """.format(round(stats.get("best_margin", 0), 2)), unsafe_allow_html=True)
            
            with col4:
                # Calculate accuracy (mock - you can replace with real data)
                accuracy = 94.7
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #fff5ea, #ffe8f0); padding: 20px; border-radius: 20px; text-align: center;">
                    <div style="font-size: 2rem;">🎯</div>
                    <div style="font-size: 1.8rem; font-weight: bold;">{accuracy}%</div>
                    <div style="font-size: 0.9rem; opacity: 0.7;">Prediction Accuracy</div>
                    <div style="margin-top: 10px; color: #10b981;">↑ 5.2% improvement</div>
                </div>
                """, unsafe_allow_html=True)

        except:
            st.warning("⚠️ Backend not connected. Showing demo data.")
            
            # Demo metrics
            col1, col2, col3, col4 = st.columns(4)
            
            col1.metric("💰 Total Predictions", "156", "+23")
            col2.metric("📈 Avg Profit", "₹2,845", "+12.5%")
            col3.metric("🔥 Best Margin", "₹4,230", "+8.3%")
            col4.metric("🎯 Accuracy", "94.7%", "+5.2%")

        st.markdown("---")

        # Professional Analytics Section
        st.markdown("## 📊 Pricing Intelligence Dashboard")
        
        try:
            data = requests.get("http://127.0.0.1:5000/history/").json()
            df = pd.DataFrame(data)
            
            if not df.empty:
                
                # Create two columns for professional visualizations
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("### 🎯 Price Optimization Insights")
                    
                    # Professional gauge chart for price optimization score
                    fig = go.Figure(go.Indicator(
                        mode = "gauge+number+delta",
                        value = 85,
                        title = {'text': "Price Optimization Score", 'font': {'size': 16}},
                        delta = {'reference': 75, 'increasing': {'color': "#10b981"}},
                        gauge = {
                            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#ff9f6e"},
                            'bar': {'color': "#ff9f6e"},
                            'bgcolor': "rgba(255,200,150,0.3)",
                            'borderwidth': 2,
                            'bordercolor': "#ffb86b",
                            'steps': [
                                {'range': [0, 50], 'color': 'rgba(255,100,100,0.2)'},
                                {'range': [50, 75], 'color': 'rgba(255,180,100,0.2)'},
                                {'range': [75, 100], 'color': 'rgba(100,255,100,0.2)'}
                            ],
                            'threshold': {
                                'line': {'color': "#ff6b8b", 'width': 4},
                                'thickness': 0.75,
                                'value': 90
                            }
                        }
                    ))
                    
                    fig.update_layout(
                        height=300,
                        margin=dict(l=20, r=20, t=40, b=20),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font={'color': "#4a3b2c"}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                    
                with col2:
                    st.markdown("### 📈 Revenue Impact Analysis")
                    
                    # Create revenue impact chart
                    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
                    before = [1200, 980, 1450, 1100, 1350]
                    after = [1450, 1180, 1720, 1320, 1580]
                    
                    fig = go.Figure(data=[
                        go.Bar(name='Before Optimization', x=products, y=before, marker_color='#ffc8a2'),
                        go.Bar(name='After Optimization', x=products, y=after, marker_color='#ff9f6e')
                    ])
                    
                    fig.update_layout(
                        title="Price Optimization Impact",
                        barmode='group',
                        height=300,
                        margin=dict(l=20, r=20, t=40, b=20),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font={'color': "#4a3b2c"},
                        legend=dict(
                            yanchor="top",
                            y=0.99,
                            xanchor="left",
                            x=0.01
                        )
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                # Additional analytics row
                st.markdown("---")
                col3, col4 = st.columns(2)
                
                with col3:
                    st.markdown("### 🎨 Price Elasticity Map")
                    
                    # Heatmap for price elasticity
                    categories = ['Electronics', 'Fashion', 'Groceries', 'Home', 'Beauty']
                    price_ranges = ['Low', 'Medium', 'High']
                    
                    elasticity_data = np.array([
                        [1.2, 0.8, 0.4],
                        [1.5, 1.1, 0.6],
                        [0.6, 0.4, 0.2],
                        [0.9, 0.7, 0.5],
                        [1.3, 0.9, 0.7]
                    ])
                    
                    fig = go.Figure(data=go.Heatmap(
                        z=elasticity_data,
                        x=price_ranges,
                        y=categories,
                        colorscale='Oranges',
                        text=elasticity_data.round(2),
                        texttemplate='%{text}',
                        textfont={"size": 12, "color": "#4a3b2c"}
                    ))
                    
                    fig.update_layout(
                        title="Price Elasticity by Category",
                        height=350,
                        margin=dict(l=20, r=20, t=40, b=20),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font={'color': "#4a3b2c"}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                with col4:
                    st.markdown("### 📊 Performance Metrics")
                    
                    # Create radial bar chart for key metrics
                    metrics = ['Profit Margin', 'Price Accuracy', 'Demand Forecast', 'Competitor Analysis', 'Market Share']
                    values = [88, 94, 82, 76, 71]
                    
                    fig = go.Figure(data=go.Scatterpolar(
                        r=values,
                        theta=metrics,
                        fill='toself',
                        marker=dict(color='#ff9f6e', size=6),
                        line=dict(color='#ff9f6e', width=2),
                        fillcolor='rgba(255, 159, 110, 0.3)'
                    ))
                    
                    fig.update_layout(
                        polar=dict(
                            radialaxis=dict(
                                visible=True,
                                range=[0, 100],
                                color="#4a3b2c"
                            ),
                            angularaxis=dict(
                                color="#4a3b2c",
                                tickfont=dict(size=10)
                            )
                        ),
                        height=350,
                        margin=dict(l=40, r=40, t=40, b=40),
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font={'color': "#4a3b2c"}
                    )
                    st.plotly_chart(fig, use_container_width=True)
                
                # Recent predictions table
                st.markdown("---")
                st.markdown("### 📋 Recent Pricing Predictions")
                
                # Create styled dataframe
                display_df = df.tail(5).copy()
                display_df = display_df.style.format({
                    'predicted_price': '₹{:.2f}',
                    'demand': '{:.0f}',
                    'profit_margin': '{:.1f}%'
                }).background_gradient(subset=['predicted_price'], cmap='Oranges')
                
                st.dataframe(display_df, use_container_width=True)
                
            else:
                st.info("📊 No prediction data available. Make your first prediction to see insights!")
                
        except Exception as e:
            st.info("📊 No data available yet. Start by making predictions in the Predict section!")
            
            # Show demo insights
            st.markdown("### 💡 Quick Insights")
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("""
                <div class="ai-box">
                    <h4>📈 Optimization Tips</h4>
                    <ul>
                        <li>Products with higher demand elasticity benefit most from price reductions</li>
                        <li>Consider competitor pricing for premium products</li>
                        <li>Seasonal trends affect optimal pricing strategies</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                st.markdown("""
                <div class="ai-box">
                    <h4>🎯 Quick Actions</h4>
                    <ul>
                        <li>Navigate to <strong>Predict</strong> to optimize prices</li>
                        <li>Check <strong>Analytics</strong> for detailed insights</li>
                        <li>Use <strong>AI Chatbot</strong> for pricing recommendations</li>
                    </ul>
                </div>
                """, unsafe_allow_html=True)

# ================= LOGIN ================= #
elif menu == "🔐 Login":
    from login import show_login
    show_login()

# ================= PREDICT ================= #
elif menu == "🎯 Predict":
    from predict import show_predict
    show_predict()

# ================= ANALYTICS ================= #
elif menu == "📊 Analytics":
    from analytics import show_analytics
    show_analytics()

# ================= HISTORY ================= #
elif menu == "📜 History":
    from history import show_history
    show_history()

# ================= CHATBOT ================= #
elif menu == "💬 AI Chatbot":
    from chatbot import show_chatbot
    show_chatbot()

# ================= LOGOUT ================= #
elif menu == "🚪 Logout":
    st.session_state.logged_in = False
    st.session_state.user = "Guest"
    st.success("✅ Logged out successfully!")
    st.balloons()
    st.rerun()