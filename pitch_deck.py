import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time

# Page configuration
st.set_page_config(
    page_title="Communication Bridge AI - Pitch Deck",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional styling with improved readability
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    .main {
        padding: 2rem;
        font-family: 'Inter', sans-serif;
    }
    .stButton>button {
        width: 100%;
        background-color: #4CAF50;
        color: white;
        padding: 0.5rem;
        border-radius: 5px;
        border: none;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #45a049;
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .metric-card {
        background: linear-gradient(135deg, #ffffff 0%, #f8f9fa 100%);
        padding: 2rem;
        border-radius: 15px;
        border-left: 5px solid #4CAF50;
        margin: 1rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 15px rgba(0,0,0,0.1);
    }
    .metric-card h3 {
        color: #1a1a1a;
        font-weight: 700;
        margin-bottom: 1rem;
        font-size: 1.4rem;
    }
    .metric-card ul {
        color: #2c3e50;
        font-size: 1.05rem;
        line-height: 1.8;
    }
    .metric-card li {
        margin-bottom: 0.5rem;
    }
    .metric-card p {
        color: #2c3e50;
        font-size: 1.05rem;
        line-height: 1.8;
    }
    .metric-card strong {
        color: #1a1a1a;
        font-weight: 600;
    }
    .highlight-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1rem 0;
        border: 2px solid #2196F3;
        box-shadow: 0 4px 6px rgba(0,0,0,0.07);
    }
    .highlight-box h3, .highlight-box h4 {
        color: #0d47a1;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    .highlight-box ul, .highlight-box ol, .highlight-box p {
        color: #1565c0;
        font-size: 1.05rem;
        line-height: 1.8;
        font-weight: 500;
    }
    .highlight-box li {
        margin-bottom: 0.5rem;
    }
    .warning-box {
        background-color: #fff3cd;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    h1 {
        color: #1976d2;
        animation: fadeInDown 0.8s ease-in;
    }
    h2 {
        color: #4CAF50;
        animation: fadeIn 1s ease-in;
    }
    .big-number {
        font-size: 3.5rem;
        font-weight: bold;
        color: #4CAF50;
        animation: countUp 1.5s ease-out;
    }
    .fade-in {
        animation: fadeIn 1s ease-in;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes countUp {
        from {
            opacity: 0;
            transform: scale(0.5);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    /* Improved table styling */
    table {
        font-size: 1.05rem;
        color: #2c3e50;
    }
    
    th {
        background-color: #4CAF50 !important;
        color: white !important;
        font-weight: 600;
    }
    
    /* Better metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        color: #1976d2;
    }
    
    /* Sidebar improvements */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🤝 Navigation")
slides = [
    "Cover",
    "The Problem",
    "Our Solution",
    "Product Demo",
    "Target Market",
    "Business Model",
    "Competitive Advantage",
    "Traction & Milestones",
    "Team",
    "Funding Ask",
    "Growth Strategy",
    "Social Impact",
    "Risks & Mitigation",
    "The Ask",
    "Contact"
]

slide_selection = st.sidebar.radio("Select Slide:", slides, index=0)

# Navigation buttons
col1, col2 = st.sidebar.columns(2)
current_index = slides.index(slide_selection)
if col1.button("⬅️ Previous") and current_index > 0:
    slide_selection = slides[current_index - 1]
if col2.button("Next ➡️") and current_index < len(slides) - 1:
    slide_selection = slides[current_index + 1]

st.sidebar.markdown("---")
st.sidebar.info(f"Slide {current_index + 1} of {len(slides)}")

# Slide 1: Cover
if slide_selection == "Cover":
    st.markdown("<h1 style='text-align: center; font-size: 3.5rem;'>🤝 Communication Bridge AI</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #666;'>Breaking Communication Barriers Through AI-Powered Sign Language Recognition</h3>", unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div style='text-align: center; padding: 2rem; background-color: #f0f2f6; border-radius: 15px;'>
            <h2 style='color: #4CAF50; margin-bottom: 1rem;'>Empowering Deaf Education in Africa</h2>
            <p style='font-size: 1.2rem; color: #555;'>EdTech Startup | November 2025</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📧 Contact Information")
        st.markdown("- **Email:** hlomohangsethuntsa3@gmail.com")
        
    with col2:
        st.markdown("### 🌐 Connect With Us")
        st.markdown("- **Whatsapp:** +266 62274073")
        

# Slide 2: The Problem
elif slide_selection == "The Problem":
    st.title("📊 The Problem")
    
    st.markdown("<div class='big-number' style='text-align: center;'>360 Million</div>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>People Worldwide Are Deaf or Hard of Hearing</h3>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Problem Statistics Chart
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        # Educational Access Gauge
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=15,
            title={'text': "Deaf Children Receiving Quality Education", 'font': {'size': 14}},
            number={'suffix': "%", 'font': {'size': 40}},
            gauge={
                'axis': {'range': [0, 100], 'tickwidth': 1},
                'bar': {'color': "#FF5722"},
                'bgcolor': "white",
                'borderwidth': 2,
                'bordercolor': "gray",
                'steps': [
                    {'range': [0, 50], 'color': '#ffebee'},
                    {'range': [50, 75], 'color': '#fff3e0'},
                    {'range': [75, 100], 'color': '#e8f5e9'}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 85
                }
            }
        ))
        
        fig_gauge.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=60, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            font={'size': 12}
        )
        
        st.plotly_chart(fig_gauge, use_container_width=True)
    
    with col_chart2:
        # Parent Knowledge Bar
        parent_data = pd.DataFrame({
            'Category': ['Parents with\nSign Language\nKnowledge', 'Parents without\nSign Language\nKnowledge'],
            'Percentage': [10, 90],
            'Color': ['#4CAF50', '#FF5722']
        })
        
        fig_parent = go.Figure(data=[go.Bar(
            x=parent_data['Percentage'],
            y=parent_data['Category'],
            orientation='h',
            text=[f"{v}%" for v in parent_data['Percentage']],
            textposition='inside',
            textfont=dict(size=20, color='white'),
            marker=dict(color=parent_data['Color']),
            hovertemplate='<b>%{y}</b><br>%{x}%<extra></extra>'
        )])
        
        fig_parent.update_layout(
            title="Deaf Children Born to Hearing Parents",
            height=300,
            showlegend=False,
            xaxis=dict(range=[0, 100], title="Percentage"),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=20, r=20, t=60, b=40)
        )
        
        st.plotly_chart(fig_parent, use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <h3>📚 Limited Educational Access</h3>
            <ul>
                <li>Only <strong>15%</strong> of deaf children receive quality education</li>
                <li>Severe shortage of sign language interpreters in schools</li>
                <li>Most educational content not accessible in sign language</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <h3>🚫 Communication Barriers</h3>
            <ul>
                <li><strong>90%</strong> of deaf children born to hearing parents who don't know sign language</li>
                <li>Social isolation and limited career opportunities</li>
                <li>No affordable, scalable communication tools</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <h3>🌍 Cultural & Linguistic Gaps</h3>
            <ul>
                <li>Indigenous sign languages (like Sesotho) underdeveloped</li>
                <li>Lack of technology supporting African sign languages</li>
                <li><strong>$1.2 trillion</strong> annual cost of untreated hearing loss globally</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.error("**The Cost:** Educational inequality perpetuates poverty cycles in deaf communities")

# Slide 3: Our Solution
elif slide_selection == "Our Solution":
    st.title("💡 Our Solution")
    st.subheader("AI-Powered Bilingual Sign Language Platform")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class='highlight-box'>
            <h3>1️⃣ Gesture → Text</h3>
            <ul>
                <li>📹 Camera captures hand gestures</li>
                <li>🤖 AI recognizes signs instantly</li>
                <li>📝 Converts to written text (Sesotho/English)</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='highlight-box'>
            <h3>2️⃣ Text → Gesture</h3>
            <ul>
                <li>⌨️ User types a message</li>
                <li>👋 System displays corresponding sign language gestures</li>
                <li>📺 Visual demonstrations for learning</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### ✨ Key Features")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Recognition Accuracy", "99.32%", "Industry Leading", delta_color="normal")
        st.metric("Processing Speed", "<100ms", "Real-time", delta_color="normal")
    with col2:
        st.metric("Languages", "2", "Sesotho & English")
        st.metric("Current Gestures", "28", "Expandable to 100+")
    with col3:
        st.success("✅ Works Offline")
        st.success("✅ Web-based")
        st.success("✅ Culturally Adapted")
    
    # Accuracy Comparison Chart
    st.markdown("### 📊 Accuracy Benchmark")
    
    accuracy_data = pd.DataFrame({
        'System': ['Communication\nBridge AI', 'Competitor A', 'Competitor B', 'Industry\nAverage'],
        'Accuracy': [99.32, 92, 87, 88.5]
    })
    
    fig_accuracy = go.Figure()
    
    fig_accuracy.add_trace(go.Bar(
        x=accuracy_data['System'],
        y=accuracy_data['Accuracy'],
        text=[f"{v}%" for v in accuracy_data['Accuracy']],
        textposition='outside',
        marker=dict(
            color=['#4CAF50', '#FFC107', '#FF9800', '#9E9E9E'],
            line=dict(color='white', width=2)
        ),
        hovertemplate='<b>%{x}</b><br>Accuracy: %{y}%<extra></extra>'
    ))
    
    fig_accuracy.add_hline(y=95, line_dash="dash", line_color="red", 
                           annotation_text="Excellence Threshold (95%)",
                           annotation_position="right")
    
    fig_accuracy.update_layout(
        height=350,
        yaxis=dict(range=[0, 105], title="Accuracy (%)"),
        xaxis_title="",
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=12)
    )
    
    st.plotly_chart(fig_accuracy, use_container_width=True)

# Slide 4: Product Demo
elif slide_selection == "Product Demo":
    st.title("🎓 Product Demo")
    st.subheader("How It Works")
    
    tab1, tab2, tab3 = st.tabs(["For Students", "For Teachers/Parents", "Technical Specs"])
    
    with tab1:
        st.markdown("""
        ### Student Workflow
        
        1. **Open web application**
        2. **Show sign to camera** (green box indicates detection area)
        3. **AI recognizes gesture immediately**
        4. **Text appears on screen**
        5. **Build sentences** letter-by-letter or use word gestures
        """)
        
        st.info("💡 The interface is designed to be intuitive and accessible for all age groups")
    
    with tab2:
        st.markdown("""
        ### Teacher/Parent Workflow
        
        1. **Type text or word**
        2. **System shows corresponding sign language gesture**
        3. **Learn proper hand positions**
        4. **Practice with visual feedback**
        """)
        
        st.success("🎯 Perfect for learning and teaching sign language at any pace")
    
    with tab3:
        st.markdown("### Technical Specifications")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **Architecture:**
            - Built on TensorFlow/Keras
            - CNN deep learning model
            - 3.4M parameters
            - Trained on 5,843+ images
            """)
        with col2:
            st.markdown("""
            **Performance:**
            - 28 gestures (A-Z + key phrases)
            - 99.32% accuracy
            - <100ms latency
            - Expandable to 100+ gestures
            """)

# Slide 5: Target Market
elif slide_selection == "Target Market":
    st.title("🎯 Target Market")
    st.subheader("Market Opportunity in Southern Africa")
    
    col1, col2 = st.columns([3, 2])
    
    with col1:
        st.markdown("### 📈 Immediate Target Users")
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Deaf Students", "200,000+", "South Africa alone")
            st.metric("Families with Deaf Children", "500,000+", "Potential users")
        with col_b:
            st.metric("Teachers", "50,000+", "Need tools")
            st.metric("Special Education Schools", "1,000+", "Institutions")
        
        # Market Size Funnel Chart
        st.markdown("### 💰 Market Size Analysis")
        market_data = pd.DataFrame({
            'Market': ['TAM', 'SAM', 'SOM'],
            'Value': [2500, 450, 45],
            'Label': ['$2.5B Global', '$450M Africa', '$45M Target']
        })
        
        fig_funnel = go.Figure(go.Funnel(
            y=market_data['Market'],
            x=market_data['Value'],
            text=market_data['Label'],
            textposition="inside",
            textfont=dict(size=16, color='white'),
            marker=dict(
                color=['#1976d2', '#4CAF50', '#FFC107'],
                line=dict(width=2, color='white')
            ),
            connector=dict(line=dict(color='gray', width=2))
        ))
        
        fig_funnel.update_layout(
            height=300,
            margin=dict(l=20, r=20, t=20, b=20),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_funnel, use_container_width=True)
    
    with col2:
        # User Distribution Chart
        st.markdown("### 👥 User Distribution")
        
        user_segments = {
            'Students': 200000,
            'Teachers': 50000,
            'Families': 500000,
            'Schools': 1000
        }
        
        fig_users = go.Figure(data=[go.Bar(
            y=list(user_segments.keys()),
            x=list(user_segments.values()),
            orientation='h',
            text=[f"{v:,}" for v in user_segments.values()],
            textposition='outside',
            marker=dict(
                color=['#4CAF50', '#2196F3', '#FF9800', '#E91E63'],
                pattern_shape=["/", ".", "x", "+"]
            ),
            hovertemplate='<b>%{y}</b><br>Count: %{x:,}<extra></extra>'
        )])
        
        fig_users.update_layout(
            height=300,
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            xaxis_title="Number of Users",
            margin=dict(l=20, r=20, t=20, b=40)
        )
        
        st.plotly_chart(fig_users, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### 🌐 Secondary Markets")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("🏥 **Healthcare**\n\nPatient communication")
    with col2:
        st.markdown("🏛️ **Government**\n\nAccessibility compliance")
    with col3:
        st.markdown("🏢 **Corporate**\n\nDEI initiatives")
    with col4:
        st.markdown("✈️ **Tourism**\n\nHospitality sectors")

# Slide 6: Business Model
elif slide_selection == "Business Model":
    st.title("🚀 Business Model")
    st.subheader("Diverse Revenue Streams")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown("""
        ### 1️⃣ B2B Education Licensing
        - **School licenses:** $500/year per school
        - **District packages:** $10,000/year (20+ schools)
        - **National partnerships:** Custom pricing
        
        ### 2️⃣ Freemium Individual Access
        - **Free:** Basic features (A-Z gestures)
        - **Premium:** $5/month (full vocabulary, offline mode)
        - **Family plan:** $12/month (5 users)
        
        ### 3️⃣ Government & NGO Contracts
        - Accessibility compliance solutions
        - National sign language digitization
        - Teacher training programs
        
        ### 4️⃣ API & White-Label Services
        - **Developer API:** $0.10/1000 requests
        - **Custom deployments** for enterprises
        """)
    
    with col2:
        st.markdown("### 📊 5-Year Revenue Projection")
        
        # Revenue Chart
        revenue_years = ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"]
        revenue_values = [120, 850, 3200, 8500, 18000]
        
        fig_revenue = go.Figure()
        fig_revenue.add_trace(go.Bar(
            x=revenue_years,
            y=revenue_values,
            text=[f"${v}K" if v < 1000 else f"${v/1000:.1f}M" for v in revenue_values],
            textposition='outside',
            marker=dict(
                color=revenue_values,
                colorscale='Greens',
                showscale=False
            ),
            hovertemplate='<b>%{x}</b><br>Revenue: $%{y}K<extra></extra>'
        ))
        
        fig_revenue.update_layout(
            title="Revenue Growth Trajectory",
            xaxis_title="Year",
            yaxis_title="Revenue ($K)",
            height=400,
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12)
        )
        
        st.plotly_chart(fig_revenue, use_container_width=True)
        
        # Revenue Breakdown Year 3
        st.markdown("### 💰 Year 3 Revenue Mix")
        revenue_streams = {
            'Schools': 250,
            'Government': 1500,
            'Premium Users': 300,
            'API': 150,
            'Corporate': 1000
        }
        
        fig_pie = go.Figure(data=[go.Pie(
            labels=list(revenue_streams.keys()),
            values=list(revenue_streams.values()),
            hole=0.4,
            marker=dict(colors=['#4CAF50', '#2196F3', '#FFC107', '#FF5722', '#9C27B0']),
            textinfo='label+percent',
            hovertemplate='<b>%{label}</b><br>$%{value}K<br>%{percent}<extra></extra>'
        )])
        
        fig_pie.update_layout(
            title="Revenue Streams (Year 3)",
            height=350,
            showlegend=True,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_pie, use_container_width=True)

# Slide 7: Competitive Advantage
elif slide_selection == "Competitive Advantage":
    st.title("🏆 Competitive Advantage")
    st.subheader("Why We Win")
    
    st.markdown("### 📊 Feature Comparison")
    
    comparison_data = {
        "Feature": ["African Sign Languages", "Accuracy", "Offline Capability", "Cultural Adaptation", "Price", "Bidirectional"],
        "Communication Bridge AI": ["✅ Sesotho + English", "✅ 99.32%", "✅ Yes", "✅ Built-in", "✅ $5/month", "✅ Sign↔Text"],
        "Competitors": ["❌ US/Euro only", "❌ 85-92%", "❌ Cloud-only", "❌ Generic", "❌ $20-50/month", "❌ One-way only"]
    }
    
    import pandas as pd
    df = pd.DataFrame(comparison_data)
    st.table(df)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 Unique Differentiators
        
        1. **First-mover** in African sign language AI
        2. **Culturally relevant** training data from local communities
        3. **Low-cost** accessible to developing regions
        4. **Offline-first** works without constant internet
        5. **Open collaboration** with deaf communities
        6. **Scalable** to multiple African languages
        """)
    
    with col2:
        st.markdown("""
        ### 🛡️ Barriers to Entry
        
        - **5,843+ labeled gesture dataset** (12+ months to replicate)
        - **Cultural knowledge** of regional sign languages
        - **Established partnerships** with deaf schools
        - **Optimized lightweight** model architecture
        """)
        
        st.success("Our deep community engagement and technical excellence create a sustainable competitive moat")

# Slide 8: Traction & Milestones
elif slide_selection == "Traction & Milestones":
    st.title("💰 Traction & Milestones")
    st.subheader("What We've Achieved")
    
    # Progress Indicators
    st.markdown("### 🎯 Overall Progress")
    
    progress_metrics = {
        'Product Development': 85,
        'Market Validation': 65,
        'Partnerships': 50,
        'Funding Pipeline': 40
    }
    
    for metric, value in progress_metrics.items():
        col_label, col_bar = st.columns([1, 3])
        with col_label:
            st.markdown(f"**{metric}**")
        with col_bar:
            st.progress(value / 100)
            st.caption(f"{value}% Complete")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ✅ Technical Milestones")
        st.success("✅ Developed CNN model (99.32% accuracy)")
        st.success("✅ Collected 5,843+ training images")
        st.success("✅ Built real-time recognition system")
        st.success("✅ Created bilingual interface (Sesotho/English)")
        st.success("✅ Web application deployed and tested")
        
        st.markdown("### ✅ Market Validation")
        st.success("✅ Pilot testing at schools/institutions")
        st.success("✅ Positive feedback from deaf community leaders")
        st.success("✅ User signups in beta phase")
        st.success("✅ Partnership discussions ongoing")
    
    with col2:
        st.markdown("### 🎯 Next 12 Months")
        st.markdown("""
        <div class='highlight-box'>
            <p><strong>Q1 2025:</strong> Launch pilot program (5 schools)</p>
            <p><strong>Q2 2025:</strong> Expand to 50 gestures, add sentence builder</p>
            <p><strong>Q3 2025:</strong> Government partnership (Dept of Education)</p>
            <p><strong>Q4 2025:</strong> Scale to 20 schools, 1,000 premium users</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🚀 24-Month Vision")
        st.markdown("""
        - Expand to 3 additional African sign languages
        - Mobile app release (iOS/Android)
        - 100+ school deployments
        - Break-even point reached
        """)

# Slide 9: Team
elif slide_selection == "Team":
    st.title("👥 The Founding Team")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <h3>CEO/Technical Lead</h3>
            <p><strong>Hlomohang Sethunts'a</strong></p>
            <ul>
                <li>Product development</li>
                <li>AI/ML engineering</li>
                <li>Computer vision expertise</li>
            </ul>
            <p><em>Personal connection to mission-driven innovation</em></p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <h3>COO</h3>
            <p><strong>To Hire</strong></p>
            <ul>
                <li>Operations</li>
                <li>School partnerships</li>
                <li>Business development</li>
            </ul>
            <p><em>Extensive network in education sector</em></p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <h3>Chief Education Officer</h3>
            <p><strong>To Hire</strong></p>
            <ul>
                <li>Curriculum integration</li>
                <li>Teacher training</li>
                <li>Special education background</li>
            </ul>
            <p><em>Years of experience in deaf education</em></p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎓 Advisory Board
        - Deaf community leaders
        - AI/ML experts
        - EdTech investors
        - Ministry of Education representatives
        """)
    
    with col2:
        st.markdown("""
        ### 💪 Why We'll Succeed
        - Deep technical expertise in AI/computer vision
        - Authentic engagement with deaf communities
        - Proven ability to execute (working product)
        - Passion-driven mission with commercial viability
        """)

# Slide 10: Funding Ask
elif slide_selection == "Funding Ask":
    st.title("💵 Funding Ask")
    
    st.markdown("<div class='big-number' style='text-align: center;'>$500,000</div>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>Seed Round Investment Opportunity</h3>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Use of Funds Visualization
    funds_data = pd.DataFrame({
        'Category': ['Product Development', 'Market Entry', 'Operations', 'Reserve'],
        'Amount': [200, 150, 100, 50],
        'Percentage': ['40%', '30%', '20%', '10%'],
        'Color': ['#4CAF50', '#2196F3', '#FF9800', '#9E9E9E']
    })
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        # Donut Chart
        fig_donut = go.Figure(data=[go.Pie(
            labels=funds_data['Category'],
            values=funds_data['Amount'],
            hole=0.5,
            marker=dict(colors=funds_data['Color']),
            text=funds_data['Percentage'],
            textposition='outside',
            textfont=dict(size=14),
            hovertemplate='<b>%{label}</b><br>$%{value}K (%{percent})<extra></extra>'
        )])
        
        fig_donut.update_layout(
            title="Use of Funds Breakdown",
            height=400,
            showlegend=True,
            legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.05),
            annotations=[dict(text='$500K', x=0.5, y=0.5, font_size=24, showarrow=False)],
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_donut, use_container_width=True)
    
    with col_chart2:
        # Waterfall Chart
        fig_waterfall = go.Figure(go.Waterfall(
            x=funds_data['Category'],
            y=funds_data['Amount'],
            text=[f"${v}K" for v in funds_data['Amount']],
            textposition="outside",
            connector={"line": {"color": "rgb(63, 63, 63)"}},
            decreasing={"marker": {"color": "#FF5722"}},
            increasing={"marker": {"color": "#4CAF50"}},
            totals={"marker": {"color": "#2196F3"}}
        ))
        
        fig_waterfall.update_layout(
            title="Fund Allocation",
            height=400,
            showlegend=False,
            yaxis_title="Amount ($K)",
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_waterfall, use_container_width=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 💰 Use of Funds Details")
        
        st.markdown("""
        #### 1. Product Development (40% - $200K)
        - Expand gesture vocabulary to 100+ signs
        - Mobile app development (iOS/Android)
        - Add video-based gesture learning
        - Multi-language support (Zulu, Xhosa)
        - Infrastructure scaling
        
        #### 2. Market Entry (30% - $150K)
        - Pilot program expansion (5 → 20 schools)
        - Marketing & community outreach
        - Sales team hiring (2 people)
        - Partnership development
        
        #### 3. Operations (20% - $100K)
        - Team expansion (4 engineers, 2 educators)
        - Office & equipment
        - Legal & compliance (data privacy)
        
        #### 4. Reserve (10% - $50K)
        - Buffer for unforeseen expenses
        - Competitive response fund
        """)
    
    with col2:
        st.markdown("### 📋 Investment Terms")
        st.markdown("""
        <div class='highlight-box'>
            <p><strong>Equity Offer:</strong> 15-20%<br><small>(negotiable)</small></p>
            <p><strong>Valuation:</strong> $2.5M<br><small>pre-money</small></p>
            <p><strong>Investor Rights:</strong><br>
            - Board observer seat<br>
            - Quarterly updates</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🚪 Exit Strategy")
        st.markdown("""
        - **Acquisition** by major EdTech platform (3-5 years)
        - **Series A** at $15M+ valuation (18-24 months)
        - **Potential acquirers:** Google, Microsoft, Duolingo, local EdTech unicorns
        """)

# Slide 11: Growth Strategy
elif slide_selection == "Growth Strategy":
    st.title("📈 Market Traction & Growth Strategy")
    st.subheader("Go-to-Market Strategy")
    
    phases = {
        "Phase 1: Proof of Concept (Months 1-6)": [
            "Deploy in 5 pilot schools (Lesotho/South Africa)",
            "Gather user feedback & testimonials",
            "Refine product based on real usage",
            "Build case studies"
        ],
        "Phase 2: Early Adoption (Months 7-12)": [
            "Partner with Department of Education",
            "Launch freemium consumer version",
            "Content marketing (YouTube, social media)",
            "Deaf community advocacy & events"
        ],
        "Phase 3: Scale (Year 2)": [
            "Expand to 50 schools across 3 countries",
            "Launch mobile apps",
            "Add 3 more sign languages",
            "Corporate partnerships (CSR programs)"
        ],
        "Phase 4: Regional Dominance (Year 3-5)": [
            "Cover all Southern African countries",
            "500+ school deployments",
            "Government contracts in 5 countries",
            "API ecosystem for developers"
        ]
    }
    
    for phase, items in phases.items():
        with st.expander(phase, expanded=True):
            for item in items:
                st.markdown(f"- {item}")
    
    st.markdown("---")
    
    col_metrics, col_growth = st.columns([1, 1])
    
    with col_metrics:
        st.markdown("### 📊 Growth Metrics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("User Acquisition Cost", "$12", "Freemium")
            st.metric("", "$200", "B2B")
            st.metric("Target Churn Rate", "<10%", "Annually")
        
        with col2:
            st.metric("Lifetime Value", "$180", "Consumer")
            st.metric("", "$2,500", "School")
            st.metric("Viral Coefficient", "1.3", "Word-of-mouth")
    
    with col_growth:
        st.markdown("### 🎯 User Growth Projection")
        
        # User Growth Chart
        months = list(range(1, 37))
        users = [50 * (1.15 ** m) for m in months]
        schools = [5 + (m // 3) * 2 for m in months]
        
        fig_growth = go.Figure()
        
        fig_growth.add_trace(go.Scatter(
            x=months,
            y=users,
            mode='lines+markers',
            name='Total Users',
            line=dict(color='#4CAF50', width=3),
            fill='tozeroy',
            fillcolor='rgba(76, 175, 80, 0.2)',
            hovertemplate='Month %{x}<br>Users: %{y:,.0f}<extra></extra>'
        ))
        
        fig_growth.add_trace(go.Scatter(
            x=months,
            y=[s * 100 for s in schools],
            mode='lines+markers',
            name='School Users',
            line=dict(color='#2196F3', width=2, dash='dash'),
            hovertemplate='Month %{x}<br>School Users: %{y:,.0f}<extra></extra>'
        ))
        
        fig_growth.update_layout(
            height=350,
            xaxis_title="Months",
            yaxis_title="Number of Users",
            yaxis_type="log",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified'
        )
        
        st.plotly_chart(fig_growth, use_container_width=True)

# Slide 12: Social Impact
elif slide_selection == "Social Impact":
    st.title("🌍 Social Impact")
    st.subheader("Beyond Profit: Changing Lives")
    
    # Impact Metrics Visualization
    col_impact1, col_impact2 = st.columns([2, 1])
    
    with col_impact1:
        st.markdown("### 📊 5-Year Impact Projection")
        
        # Multi-metric Impact Chart
        years = ['Year 1', 'Year 2', 'Year 3', 'Year 4', 'Year 5']
        students = [5000, 15000, 30000, 42000, 50000]
        teachers = [500, 1500, 3000, 4200, 5000]
        jobs = [20, 60, 120, 170, 200]
        
        fig_impact = go.Figure()
        
        fig_impact.add_trace(go.Scatter(
            x=years, y=students, name='Students Impacted',
            mode='lines+markers', line=dict(color='#4CAF50', width=3),
            fill='tozeroy', fillcolor='rgba(76, 175, 80, 0.2)',
            hovertemplate='%{x}<br>Students: %{y:,}<extra></extra>'
        ))
        
        fig_impact.add_trace(go.Scatter(
            x=years, y=teachers, name='Teachers Trained',
            mode='lines+markers', line=dict(color='#2196F3', width=3),
            hovertemplate='%{x}<br>Teachers: %{y:,}<extra></extra>'
        ))
        
        fig_impact.add_trace(go.Scatter(
            x=years, y=[j*10 for j in jobs], name='Jobs Created (x10)',
            mode='lines+markers', line=dict(color='#FF9800', width=3),
            hovertemplate='%{x}<br>Jobs: %{y:,}<extra></extra>'
        ))
        
        fig_impact.update_layout(
            height=350,
            yaxis_title="Impact Scale",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            hovermode='x unified'
        )
        
        st.plotly_chart(fig_impact, use_container_width=True)
    
    with col_impact2:
        st.markdown("### 🎯 UN SDG Alignment")
        
        # SDG Radar Chart
        sdg_categories = ['Quality<br>Education', 'Reduced<br>Inequalities', 'Decent<br>Work', 'Innovation<br>& Infrastructure', 'Partnerships']
        sdg_scores = [95, 90, 85, 80, 88]
        
        fig_radar = go.Figure(data=go.Scatterpolar(
            r=sdg_scores,
            theta=sdg_categories,
            fill='toself',
            fillcolor='rgba(76, 175, 80, 0.3)',
            line=dict(color='#4CAF50', width=2),
            marker=dict(size=8, color='#4CAF50')
        ))
        
        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], tickfont=dict(size=10)),
                angularaxis=dict(tickfont=dict(size=10))
            ),
            height=350,
            showlegend=False,
            paper_bgcolor='rgba(0,0,0,0)'
        )
        
        st.plotly_chart(fig_radar, use_container_width=True)
    
    st.markdown("---")
    
    st.markdown("### 🎯 Impact Metrics (5-Year Goal)")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <h3>📚 Educational Access</h3>
            <ul>
                <li><strong>50,000</strong> deaf students with better learning tools</li>
                <li><strong>5,000</strong> teachers trained in sign language basics</li>
                <li><strong>80%</strong> improvement in deaf student literacy rates</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <h3>🤝 Community Integration</h3>
            <ul>
                <li><strong>100,000</strong> hearing individuals learn basic sign language</li>
                <li><strong>60%</strong> reduction in social isolation scores</li>
                <li><strong>200</strong> jobs created in deaf community</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <h3>🏆 Recognition & Awards</h3>
            <ul>
                <li>UN SDG Impact Award</li>
                <li>African EdTech Innovation Prize</li>
                <li>Social Enterprise Certification</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🌱 Sustainability Commitment
        - 10% of profits fund free access for underserved schools
        - Open-source contribution of anonymized training data
        - Partnership with deaf organizations for continuous feedback
        """)
    
    with col2:
        st.markdown("""
        ### 🎯 UN SDG Alignment
        - **Goal 4:** Quality Education
        - **Goal 10:** Reduced Inequalities
        - **Goal 8:** Decent Work (employment for deaf community)
        """)

# Slide 13: Risks & Mitigation
elif slide_selection == "Risks & Mitigation":
    st.title("⚠️ Risks & Mitigation")
    st.subheader("Addressing Challenges Head-On")
    
    st.markdown("### 🔧 Technical Risks")
    
    tech_risks = {
        "Accuracy drops in real-world conditions": "Continuous learning, diverse training data, user feedback loop",
        "Hardware requirements too high": "Optimize for low-end devices, progressive web app",
        "Scalability issues": "Cloud infrastructure (AWS/Azure), load balancing"
    }
    
    for risk, mitigation in tech_risks.items():
        col1, col2 = st.columns([1, 1])
        with col1:
            st.error(f"**Risk:** {risk}")
        with col2:
            st.success(f"**Mitigation:** {mitigation}")
    
    st.markdown("### 📊 Market Risks")
    
    market_risks = {
        "Slow school adoption": "Freemium consumer version, government partnerships",
        "Competitor entry": "Strong IP, first-mover advantage, community relationships",
        "Low willingness to pay": "Tiered pricing, prove ROI through pilots"
    }
    
    for risk, mitigation in market_risks.items():
        col1, col2 = st.columns([1, 1])
        with col1:
            st.error(f"**Risk:** {risk}")
        with col2:
            st.success(f"**Mitigation:** {mitigation}")
    
    st.markdown("### 🏢 Operational Risks")
    
    ops_risks = {
        "Key team member departure": "Cross-training, advisor network, equity retention",
        "Funding gap": "Multiple revenue streams, lean operations, grant applications",
        "Regulatory compliance": "Legal advisor, data privacy expert, certifications"
    }
    
    for risk, mitigation in ops_risks.items():
        col1, col2 = st.columns([1, 1])
        with col1:
            st.error(f"**Risk:** {risk}")
        with col2:
            st.success(f"**Mitigation:** {mitigation}")
    
    st.markdown("---")
    
    st.info("""
    ### ✅ We've De-risked:
    - Product works (proven 99.32% accuracy)
    - Target users exist and are reachable
    - Business model validated through pilots
    - Technical feasibility confirmed
    """)

# Slide 14: The Ask
elif slide_selection == "The Ask":
    st.title("🎯 The Ask & Call to Action")
    st.subheader("Join Us in Bridging the Communication Gap")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🙏 What We're Asking")
        st.markdown("""
        <div class='highlight-box'>
            <h4>💰 $500K seed investment</h4>
            <h4>🤝 Strategic partnerships</h4>
            <p><small>EdTech, Government, NGOs</small></p>
            <h4>🌐 Network introductions</h4>
            <p><small>Schools, investors, advisors</small></p>
            <h4>📣 Advocacy support</h4>
            <p><small>Amplify our mission</small></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 🎁 What You Get")
        st.markdown("""
        - 📈 **15-20% equity** in high-growth EdTech startup
        - 🌟 **Social impact** aligned with ESG goals
        - 💼 **Board observer seat** and quarterly updates
        - 🚀 **First-mover advantage** in $450M+ market
        """)
    
    with col2:
        st.markdown("### 💪 Why Invest Now")
        st.markdown("""
        <div class='metric-card'>
            <ol>
                <li><strong>Proven technology</strong> (99.32% accuracy)</li>
                <li><strong>Massive underserved market</strong> (200K+ students)</li>
                <li><strong>Strong unit economics</strong> (80%+ gross margins)</li>
                <li><strong>Passionate, capable team</strong></li>
                <li><strong>Clear path to profitability</strong> (Year 3)</li>
                <li><strong>Multiple exit opportunities</strong></li>
            </ol>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### ⏭️ Next Steps")
        st.markdown("""
        1. Schedule follow-up meeting for deep dive
        2. Product demo & pilot school visit
        3. Due diligence materials shared
        4. Term sheet negotiation
        5. Close within 60 days
        """)

# Slide 15: Contact
elif slide_selection == "Contact":
    st.title("📞 Contact & Thank You")
    st.markdown("<h3 style='text-align: center;'>Let's Change Lives Together</h3>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class='highlight-box' style='text-align: center;'>
            <h2>🤝 Communication Bridge AI</h2>
            <br>
            <p style='font-size: 1.1rem;'>
            📧 <strong>Email:</strong> hlomohangsethuntsa3@gmail.com<br>
            📱 <strong>Phone:</strong> +26662274073<br>
            💼 <strong>LinkedIn:</strong> Hlomohang Sethunts'a<br>
            
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("**Project Repository**\n\nGitHub Link")
    
    with col2:
        st.info("**Demo Video**\n\nYouTube/Vimeo Link")
    
    with col3:
        st.info("**Press Kit**\n\nDownload Link")
    
    st.markdown("---")
    
    st.markdown("### 📎 Appendix Materials Available:")
    st.markdown("""
    - Detailed financial projections (5-year)
    - Technical architecture documentation
    - User testimonials & case studies
    - Market research data
    - Team bios & credentials
    - Letters of intent from pilot schools
    - Competitive analysis deep dive
    """)
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style='text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 15px; color: white;'>
        <h3>"Technology alone doesn't change the world—but accessible technology in the hands of underserved communities does."</h3>
        <br>
        <h2>Thank you for considering Communication Bridge AI.</h2>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>Communication Bridge AI © 2025 | Confidential & Proprietary</p>
    <p style='font-size: 0.8rem;'>This presentation contains confidential information. Do not distribute without permission.</p>
</div>
""", unsafe_allow_html=True)
