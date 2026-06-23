import streamlit as st
import requests
import re
import time

def show_chatbot():

    # Initialize session state for chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    
    if "chat_input" not in st.session_state:
        st.session_state.chat_input = ""
    
    # Beautiful Header with Hero Card
    st.markdown("""
    <div class="hero-card" style="text-align: center; margin-bottom: 2rem;">
        <h1 style="font-size: 2.5rem; margin-bottom: 0.5rem;">🤖 AI Pricing Assistant</h1>
        <p style="font-size: 1.1rem; opacity: 0.9;">Your intelligent pricing advisor for smarter business decisions</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Check backend status
    backend_available = False
    try:
        response = requests.get("http://127.0.0.1:5000/", timeout=2)
        if response.status_code == 200:
            backend_available = True
    except:
        backend_available = False
   
    
    # Quick Tips Section
    with st.expander("💡 Quick Tips & Examples", expanded=False):
        st.markdown("""
        <div style="padding: 1rem;">
            <h4>📝 How to use the AI Pricing Assistant:</h4>
            <p>Simply enter your product details in any of these formats:</p>
            <ul>
                <li><code>cost 200 competitor 400 demand 5</code></li>
                <li><code>My cost is 250, competitor price 450, demand score 7</code></li>
                <li><code>cost=180 comp=380 demand=high 6</code></li>
                <li><code>200 400 5</code> (just the numbers)</li>
            </ul>
            <h4>🎯 Example Queries:</h4>
            <div style="background: #f5f5f5; padding: 1rem; border-radius: 10px;">
                <p>• <strong>Basic:</strong> cost 150 competitor 300 demand 8</p>
                <p>• <strong>Detailed:</strong> Product cost is 220, competitor selling at 450, demand is high at 9</p>
                <p>• <strong>Simple:</strong> 180 360 6</p>
            </div>
            <p style="margin-top: 1rem;">✨ The AI will analyze your inputs and provide detailed pricing recommendations!</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Chat Interface
    st.markdown("---")
    st.markdown("### 💬 Conversation")
    
    # Create chat container
    chat_container = st.container()
    
    # Display chat history
    with chat_container:
        if not st.session_state.chat_messages:
            # Welcome message
            welcome_msg = """Hello! I'm your AI Pricing Assistant. Enter your product details (cost, competitor price, demand) and I'll help you determine the optimal price!

**Example:** cost 150 competitor 300 demand 8

*Note: Demand score should be between 1-10 (1=very low, 10=very high)*"""
            
            st.markdown(f"""
            <div style="display: flex; margin-bottom: 1rem;">
                <div style="background: linear-gradient(135deg, #f0eaf8, #f8f0f5); border-radius: 18px; padding: 12px 18px; max-width: 80%;">
                    <span style="font-size: 1.2rem;">🤖</span> 
                    <span style="margin-left: 8px;">{welcome_msg}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            for message in st.session_state.chat_messages:
                if message["role"] == "user":
                    st.markdown(f"""
                    <div style="display: flex; justify-content: flex-end; margin-bottom: 1rem;">
                        <div style="background: linear-gradient(135deg, #7a6a90, #a56c8c); color: white; border-radius: 18px; padding: 12px 18px; max-width: 80%;">
                            <span style="font-size: 1.2rem;">👤</span> 
                            <span style="margin-left: 8px;">{message["content"]}</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div style="display: flex; margin-bottom: 1rem;">
                        <div style="background: linear-gradient(135deg, #f0eaf8, #f8f0f5); border-radius: 18px; padding: 12px 18px; max-width: 80%;">
                            <span style="font-size: 1.2rem;">🤖</span> 
                            <span style="margin-left: 8px;">{message["content"]}</span>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
    
    # Input Section
    st.markdown("---")
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_input(
            "💬 Type your query here...",
            value=st.session_state.chat_input,
            placeholder="Example: cost 200 competitor 400 demand 5",
            key="chat_input_field",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button("📤 Send", type="primary", use_container_width=True)
    
    # Quick action buttons
    st.markdown("### 🚀 Quick Actions")
    quick_col1, quick_col2, quick_col3, quick_col4 = st.columns(4)
    
    with quick_col1:
        if st.button("💰 Cost 150", use_container_width=True):
            user_input = "cost 150 competitor 300 demand 8"
            send_button = True
    
    with quick_col2:
        if st.button("🏷️ Cost 250", use_container_width=True):
            user_input = "cost 250 competitor 450 demand 7"
            send_button = True
    
    with quick_col3:
        if st.button("📈 High Demand", use_container_width=True):
            user_input = "cost 180 competitor 350 demand 9"
            send_button = True
    
    with quick_col4:
        if st.button("📉 Low Demand", use_container_width=True):
            user_input = "cost 200 competitor 400 demand 3"
            send_button = True
    
    def extract_numbers(text):
        """Extract numbers from text, handling various formats"""
        # Find all numbers in the text
        numbers = re.findall(r'\d+\.?\d*', text)
        # Convert to integers or floats
        return [float(num) if '.' in num else int(num) for num in numbers]
    
    def get_pricing_advice(cost, competitor, demand):
        """Generate pricing advice based on inputs"""
        # Calculate base recommended price
        price_factor = 0.6 + (demand - 5) * 0.03  # Demand adjustment
        price_factor = max(0.4, min(0.8, price_factor))  # Keep between 0.4 and 0.8
        
        recommended_price = cost + (competitor - cost) * price_factor
        
        # Calculate profit margin
        profit_margin = ((recommended_price - cost) / cost) * 100
        
        # Price position relative to competitor
        price_position = (recommended_price / competitor) * 100
        
        return recommended_price, profit_margin, price_position
    
    def generate_insights(cost, competitor, demand, recommended_price, profit_margin, price_position):
        """Generate comprehensive insights"""
        
        insights = []
        
        # Price recommendation
        insights.append(f"**✨ Recommended Price:** **₹{recommended_price:.2f}**")
        insights.append("")
        
        # Business metrics
        insights.append("**📊 Business Metrics:**")
        insights.append(f"• **Profit Margin:** {profit_margin:.1f}%")
        insights.append(f"• **Price vs Competitor:** {price_position:.0f}% of competitor price")
        insights.append(f"• **Potential Profit per Unit:** ₹{recommended_price - cost:.2f}")
        insights.append("")
        
        # Demand analysis
        if demand >= 8:
            insights.append("**🔥 Demand Analysis:** High demand detected! Customers are willing to pay premium prices.")
        elif demand >= 6:
            insights.append("**📈 Demand Analysis:** Good demand. Balanced pricing strategy recommended.")
        elif demand >= 4:
            insights.append("**📊 Demand Analysis:** Moderate demand. Focus on value proposition.")
        else:
            insights.append("**📉 Demand Analysis:** Low demand. Consider promotional strategies or bundle offers.")
        insights.append("")
        
        # Pricing strategy recommendations
        if profit_margin > 50:
            insights.append("**✅ Pricing Strategy:** Excellent profit margin! Consider premium positioning and value-added services.")
        elif profit_margin > 30:
            insights.append("**👍 Pricing Strategy:** Good profit margin. Maintain current strategy with minor optimizations.")
        elif profit_margin > 15:
            insights.append("**📊 Pricing Strategy:** Moderate margin. Look for cost optimization opportunities.")
        else:
            insights.append("**⚠️ Pricing Strategy:** Low margin. Consider reducing costs or increasing price slightly.")
        
        # Specific recommendations based on competitor comparison
        if price_position < 80:
            insights.append("**🎯 Competitive Position:** Your price is significantly below competitor. Good for market penetration. Consider gradual price increases.")
        elif price_position < 95:
            insights.append("**⚖️ Competitive Position:** Slightly below competitor. Competitive advantage without leaving money on the table.")
        elif price_position < 110:
            insights.append("**💪 Competitive Position:** Aligned with market. Good balance of competitiveness and profitability.")
        else:
            insights.append("**✨ Competitive Position:** Premium pricing. Ensure superior product quality and customer service.")
        
        # Demand-specific recommendations
        if demand > 8 and profit_margin < 40:
            insights.append("**🚀 Opportunity:** High demand but moderate margin. Consider a 5-10% price increase to capture more value.")
        elif demand < 4 and profit_margin > 40:
            insights.append("**💡 Opportunity:** Low demand but high margin. Consider promotional offers to stimulate demand.")
        
        return "\n".join(insights)
    
    # Process the input
    if send_button and user_input:
        # Add user message to chat history
        st.session_state.chat_messages.append({
            "role": "user",
            "content": user_input
        })
        
        # Clear input field for next message
        st.session_state.chat_input = ""
        
        # Show thinking animation
        with st.spinner("🤔 AI is analyzing your inputs..."):
            try:
                # 🔥 Extract numbers from input
                numbers = extract_numbers(user_input)
                
                # Handle different input formats
                if len(numbers) < 3:
                    error_message = """⚠️ **Missing Information**

Please provide at least 3 numbers:
1. **Cost** - Your product cost
2. **Competitor Price** - Competitor's selling price
3. **Demand Score** - Demand level (1-10)

**Examples:**
• `cost 200 competitor 400 demand 5`
• `200 400 5`
• `My cost is 250, competitor at 450, demand is 7`"""
                    
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": error_message
                    })
                    st.rerun()
                
                cost, competitor, demand = numbers[0], numbers[1], numbers[2]
                
                # Validate numbers are reasonable
                if cost <= 0:
                    error_message = "⚠️ **Invalid Cost**\n\nCost must be greater than 0. Please enter a valid cost value."
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": error_message
                    })
                    st.rerun()
                
                if competitor <= 0:
                    error_message = "⚠️ **Invalid Competitor Price**\n\nCompetitor price must be greater than 0. Please enter a valid competitor price."
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": error_message
                    })
                    st.rerun()
                
                if demand < 1 or demand > 10:
                    error_message = f"⚠️ **Invalid Demand Score**\n\nDemand score should be between **1 and 10**. You entered: {demand}\n\n• 1-3: Very Low Demand\n• 4-6: Moderate Demand\n• 7-8: High Demand\n• 9-10: Very High Demand"
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "content": error_message
                    })
                    st.rerun()
                
                # Calculate pricing metrics
                recommended_price, profit_margin, price_position = get_pricing_advice(cost, competitor, demand)
                
                # Try to call AI API if backend is available
                ai_response = None
                if backend_available:
                    try:
                        response = requests.post(
                            "http://127.0.0.1:5000/ai/explain",
                            json={
                                "cost": cost,
                                "competitor": competitor,
                                "demand": demand,
                                "predicted_price": recommended_price
                            },
                            timeout=5
                        )
                        
                        if response.status_code == 200:
                            data = response.json()
                            ai_response = data.get("explanation", None)
                    except:
                        pass  # Fall back to local insights
                
                # Generate response
                if ai_response:
                    # Use AI response from backend
                    enhanced_answer = f"""
{ai_response}

---
**📊 Quick Analysis:**
• 💰 **Profit Margin:** {profit_margin:.1f}%
• 🎯 **Price Position:** {price_position:.0f}% of competitor
• 📈 **Demand Impact:** {'High' if demand > 7 else 'Medium' if demand > 4 else 'Low'}
                    """
                else:
                    # Use local insights generator
                    insights = generate_insights(cost, competitor, demand, recommended_price, profit_margin, price_position)
                    
                    enhanced_answer = f"""
{insights}

---
*🤖 Powered by AI Pricing Engine*
                    """
                
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": enhanced_answer
                })
                
            except Exception as e:
                error_message = f"❌ **Error Processing Request**\n\n{str(e)}\n\nPlease check your input format and try again."
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": error_message
                })
        
        # Rerun to update the chat display
        st.rerun()
    
    # Clear chat history button
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chat_messages = []
            st.rerun()
    
    with col2:
        if st.button("📋 Copy Last Response", use_container_width=True):
            if st.session_state.chat_messages:
                last_message = st.session_state.chat_messages[-1]["content"]
                st.toast("📋 Response ready to copy!", icon="✅")
                st.info("Select the text above to copy it")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 1rem; opacity: 0.7; font-size: 0.85rem;">
        <p>✨ Powered by AI | Get intelligent pricing recommendations | Ask anything about pricing strategy</p>
    </div>
    """, unsafe_allow_html=True)