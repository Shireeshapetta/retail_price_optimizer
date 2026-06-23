import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import numpy as np

def show_history():

    # 🔥 Beautiful Header with Animation
    st.markdown("""
    <div class="hero-card" style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-size: 2.5rem; margin-bottom: 0.5rem;">📜 Prediction History</h1>
        <p style="font-size: 1.1rem; opacity: 0.9;">Track and analyze your pricing predictions over time</p>
    </div>
    """, unsafe_allow_html=True)

    # 🔒 Login check
    if not st.session_state.get("logged_in"):
        st.warning("🔒 Please login first")
        return

    # 🔄 Fetch data with loading animation
    with st.spinner("🔄 Fetching your prediction history..."):
        try:
            response = requests.get("http://127.0.0.1:5000/history/")
            data = response.json()

            if not data:
                st.markdown("""
                <div style="text-align: center; padding: 3rem; background: rgba(255,255,250,0.9); border-radius: 2rem;">
                    <h3>📭 No Predictions Yet</h3>
                    <p>Start making predictions to see your history here!</p>
                </div>
                """, unsafe_allow_html=True)
                return

            df = pd.DataFrame(data)
            
            # Convert timestamp to datetime if exists
            if 'timestamp' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
            else:
                df['timestamp'] = datetime.now()
            
            # Ensure numeric columns are properly formatted and handle negative/zero values
            df['predicted_price'] = pd.to_numeric(df['predicted_price'], errors='coerce').fillna(0)
            df['cost'] = pd.to_numeric(df['cost'], errors='coerce').fillna(0)
            
            # Remove any rows with zero or negative values that might cause issues
            df = df[df['predicted_price'] > 0]
            df = df[df['cost'] > 0]
            
            if len(df) == 0:
                st.warning("⚠️ No valid data available after cleaning")
                return

        except Exception as e:
            st.error(f"❌ Backend error: {e}")
            return

    # ================= SUMMARY METRICS WITH ENHANCED CARDS ================= #
    st.markdown("## 📊 Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)

    total = len(df)
    avg_price = df["predicted_price"].mean()
    max_price = df["predicted_price"].max()
    avg_cost = df["cost"].mean()
    
    # Enhanced metric cards with custom styling
    col1.metric("📦 Total Predictions", f"{total}", delta=None)
    col2.metric("💰 Average Price", f"₹{round(avg_price,2)}", delta=f"{((avg_price/avg_cost)-1)*100:.1f}% margin" if avg_cost > 0 else None)
    col3.metric("🔥 Highest Price", f"₹{round(max_price,2)}", delta=None)
    col4.metric("📊 Average Cost", f"₹{round(avg_cost,2)}", delta=None)

    # Additional metrics row
    st.markdown("---")
    
    # Calculate additional insights
    price_range = df["predicted_price"].max() - df["predicted_price"].min()
    median_price = df["predicted_price"].median()
    total_value = df["predicted_price"].sum()
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("📈 Price Range", f"₹{round(price_range,2)}", delta=None)
    col2.metric("🎯 Median Price", f"₹{round(median_price,2)}", delta=None)
    col3.metric("💎 Total Value", f"₹{round(total_value,2):,}", delta=None)
    col4.metric("📅 Total Records", f"{len(df)}", delta=None)

    # ================= INTERACTIVE CHARTS WITH PLOTLY ================= #
    st.markdown("---")
    st.markdown("## 📈 Advanced Analytics")
    
    # Create tabs for different chart types
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Price Trend", "💹 Cost vs Price", "📊 Distribution", "🔥 Heatmap"])
    
    with tab1:
        # Interactive line chart with Plotly
        fig1 = go.Figure()
        
        fig1.add_trace(go.Scatter(
            x=df.index,
            y=df["predicted_price"],
            mode='lines+markers',
            name='Predicted Price',
            line=dict(color='#a56c8c', width=3),
            marker=dict(size=8, color='#7a6a90', symbol='circle'),
            hovertemplate='Prediction #%{x}<br>Price: ₹%{y:.2f}<extra></extra>'
        ))
        
        fig1.add_trace(go.Scatter(
            x=df.index,
            y=df["cost"],
            mode='lines+markers',
            name='Cost',
            line=dict(color='#6e8a7a', width=2, dash='dash'),
            marker=dict(size=6, color='#8faa9a', symbol='diamond'),
            hovertemplate='Prediction #%{x}<br>Cost: ₹%{y:.2f}<extra></extra>'
        ))
        
        fig1.update_layout(
            title="Price Trend Over Time",
            xaxis_title="Prediction Number",
            yaxis_title="Amount (₹)",
            hovermode='x unified',
            template='plotly_white',
            height=450,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        
        st.plotly_chart(fig1, use_container_width=True)
    
    with tab2:
        # FIXED: Remove size parameter to avoid negative/zero values
        fig2 = px.scatter(
            df, 
            x="cost", 
            y="predicted_price",
            color="predicted_price",
            color_continuous_scale="Viridis",
            title="Cost vs Price Analysis",
            labels={"cost": "Cost (₹)", "predicted_price": "Predicted Price (₹)"},
            trendline="ols",
            hover_data={'predicted_price': ':.2f', 'cost': ':.2f'}
        )
        
        # Ensure marker sizes are positive and reasonable
        fig2.update_traces(
            marker=dict(
                size=10,
                opacity=0.7
            )
        )
        
        fig2.update_layout(
            height=450,
            template='plotly_white'
        )
        
        st.plotly_chart(fig2, use_container_width=True)
        
        # Correlation insight
        correlation = df["cost"].corr(df["predicted_price"])
        st.info(f"📊 **Correlation between Cost and Price:** {correlation:.3f} - {'Strong positive correlation' if correlation > 0.7 else 'Moderate correlation' if correlation > 0.4 else 'Weak correlation'}")
    
    with tab3:
        # Distribution charts
        col1, col2 = st.columns(2)
        
        with col1:
            # FIXED: Handle histogram with proper bins
            fig3 = px.histogram(
                df, 
                x="predicted_price",
                nbins=min(20, len(df)),  # Limit bins based on data size
                title="Price Distribution",
                color_discrete_sequence=['#a56c8c'],
                labels={"predicted_price": "Price (₹)"}
            )
            fig3.update_layout(height=400, template='plotly_white')
            st.plotly_chart(fig3, use_container_width=True)
        
        with col2:
            # FIXED: Box plot with proper y-axis
            fig4 = px.box(
                df,
                y="predicted_price",
                title="Price Range Analysis",
                color_discrete_sequence=['#7a6a90'],
                labels={"predicted_price": "Price (₹)"}
            )
            fig4.update_layout(height=400, template='plotly_white')
            st.plotly_chart(fig4, use_container_width=True)
    
    with tab4:
        # Create a correlation heatmap if multiple numeric columns exist
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
        if len(numeric_cols) > 1:
            corr_matrix = df[numeric_cols].corr()
            
            fig5 = go.Figure(data=go.Heatmap(
                z=corr_matrix.values,
                x=corr_matrix.columns,
                y=corr_matrix.columns,
                colorscale='RdBu',
                text=corr_matrix.values.round(3),
                texttemplate='%{text}',
                textfont={"size": 10},
                hoverongaps=False,
                zmin=-1,
                zmax=1
            ))
            
            fig5.update_layout(
                title="Correlation Heatmap",
                height=450,
                template='plotly_white'
            )
            
            st.plotly_chart(fig5, use_container_width=True)
        else:
            st.info("Not enough numeric columns for correlation analysis")

    # ================= AI INSIGHT BOX ================= #
    st.markdown("---")
    st.markdown("## 🤖 AI-Powered Insights")
    
    # Calculate additional insights
    avg_margin = ((avg_price / avg_cost) - 1) * 100 if avg_cost > 0 else 0
    price_volatility = df["predicted_price"].std() / df["predicted_price"].mean() * 100 if df["predicted_price"].mean() > 0 else 0
    
    # Generate dynamic insights
    insights = []
    
    if avg_margin > 50:
        insights.append("🚀 **High Profit Margin:** Your average margin is exceptional!")
    elif avg_margin > 30:
        insights.append("💰 **Good Profit Margin:** Healthy margins across predictions.")
    else:
        insights.append("📈 **Margin Opportunity:** Consider optimizing cost structures.")
    
    if price_volatility > 30:
        insights.append("⚡ **Price Volatility:** High price variation detected. Check market factors.")
    elif price_volatility > 15:
        insights.append("📊 **Moderate Variation:** Prices show healthy diversity.")
    else:
        insights.append("🎯 **Price Stability:** Consistent pricing patterns observed.")
    
    if len(df) > 10:
        recent_trend = df["predicted_price"].tail(5).mean() - df["predicted_price"].head(5).mean()
        if recent_trend > 0:
            insights.append("📈 **Upward Trend:** Recent predictions show increasing prices.")
        elif recent_trend < 0:
            insights.append("📉 **Downward Trend:** Recent predictions show decreasing prices.")
        else:
            insights.append("➡️ **Stable Trend:** Prices remain relatively stable.")
    
    # Find best and worst predictions
    best_price = df.loc[df["predicted_price"].idxmax()] if len(df) > 0 else None
    worst_price = df.loc[df["predicted_price"].idxmin()] if len(df) > 0 else None
    
    st.markdown(f"""
    <div class="ai-box">
        <h4>📊 Key Metrics Summary</h4>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; margin: 1rem 0;">
            <div>
                <strong>📈 Average Margin:</strong> {avg_margin:.1f}%<br>
                <strong>🎯 Price Volatility:</strong> {price_volatility:.1f}%<br>
                <strong>💎 Total Value:</strong> ₹{total_value:,.2f}
            </div>
            <div>
                <strong>🏆 Best Prediction:</strong> ₹{best_price['predicted_price']:.2f}<br>
                <strong>📉 Lowest Prediction:</strong> ₹{worst_price['predicted_price']:.2f}<br>
                <strong>📊 Price Range:</strong> ₹{price_range:.2f}
            </div>
        </div>
        
        <h4>💡 Smart Insights</h4>
        <ul>
            {''.join([f'<li>{insight}</li>' for insight in insights])}
        </ul>
        
        <p style="margin-top: 1rem; font-size: 0.9rem; opacity: 0.8;">
        ⚡ Based on {total} predictions | Last updated: {df['timestamp'].iloc[-1].strftime('%Y-%m-%d %H:%M') if 'timestamp' in df else 'N/A'}
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ================= FILTERABLE DATA TABLE ================= #
    st.markdown("---")
    st.markdown("## 📋 Detailed Data Explorer")
    
    # Add filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        price_range_filter = st.slider(
            "💰 Filter by Price",
            min_value=float(df["predicted_price"].min()),
            max_value=float(df["predicted_price"].max()),
            value=(float(df["predicted_price"].min()), float(df["predicted_price"].max()))
        )
    
    with col2:
        cost_range_filter = st.slider(
            "📊 Filter by Cost",
            min_value=float(df["cost"].min()),
            max_value=float(df["cost"].max()),
            value=(float(df["cost"].min()), float(df["cost"].max()))
        )
    
    with col3:
        if 'timestamp' in df:
            df['date'] = df['timestamp'].dt.date
            min_date = df['date'].min()
            max_date = df['date'].max()
            if min_date and max_date:
                date_filter = st.date_input(
                    "📅 Filter by Date",
                    value=(min_date, max_date)
                )
    
    # Apply filters
    filtered_df = df.copy()
    filtered_df = filtered_df[
        (filtered_df["predicted_price"] >= price_range_filter[0]) &
        (filtered_df["predicted_price"] <= price_range_filter[1]) &
        (filtered_df["cost"] >= cost_range_filter[0]) &
        (filtered_df["cost"] <= cost_range_filter[1])
    ]
    
    if 'timestamp' in df and len(date_filter) == 2:
        filtered_df = filtered_df[
            (filtered_df['date'] >= date_filter[0]) &
            (filtered_df['date'] <= date_filter[1])
        ]
    
    # Display filtered count
    st.caption(f"Showing {len(filtered_df)} of {len(df)} records")
    
    # Enhanced dataframe with formatting
    display_df = filtered_df.copy()
    
    # Format columns for better display
    if 'predicted_price' in display_df.columns:
        display_df['predicted_price'] = display_df['predicted_price'].apply(lambda x: f"₹{x:,.2f}")
    if 'cost' in display_df.columns:
        display_df['cost'] = display_df['cost'].apply(lambda x: f"₹{x:,.2f}")
    if 'timestamp' in display_df.columns:
        display_df['timestamp'] = display_df['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
    
    # Add margin column
    if 'cost' in df.columns and 'predicted_price' in df.columns and len(filtered_df) > 0:
        margin = ((filtered_df['predicted_price'] - filtered_df['cost']) / filtered_df['cost'] * 100).round(1)
        display_df['margin_%'] = margin.apply(lambda x: f"{x:.1f}%")
    
    # Display with styling
    st.dataframe(
        display_df.tail(20), 
        use_container_width=True,
        column_config={
            "predicted_price": st.column_config.TextColumn("💰 Price"),
            "cost": st.column_config.TextColumn("💵 Cost"),
            "margin_%": st.column_config.TextColumn("📈 Margin"),
            "timestamp": st.column_config.TextColumn("🕐 Timestamp")
        }
    )
    
    # Export options
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        export_button = st.button("📥 Export to CSV", use_container_width=True)
        if export_button:
            # Create CSV without formatting
            export_df = filtered_df.copy()
            if 'date' in export_df.columns:
                export_df = export_df.drop(columns=['date'])
            csv = export_df.to_csv(index=False)
            st.download_button(
                label="⬇️ Download CSV",
                data=csv,
                file_name=f"prediction_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True,
                key="download_csv"
            )
    
    with col2:
        if st.button("🗑️ Clear Filters", use_container_width=True):
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; opacity: 0.7; font-size: 0.85rem;">
        <p>✨ Powered by AI | Last updated in real-time | Data is stored securely</p>
    </div>
    """, unsafe_allow_html=True)