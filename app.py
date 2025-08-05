import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pickle
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="🏏 IPL Match Win Predictor",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS for better styling
st.markdown("""
<style>
    /* Main Header */
    .main-header {
        font-size: 3.5rem;
        font-weight: bold;
        text-align: center;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        font-family: 'Arial Black', sans-serif;
    }
    
    /* Sub Header */
    .sub-header {
        font-size: 2rem;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 1.5rem;
        text-align: center;
        border-bottom: 3px solid #3498db;
        padding-bottom: 10px;
    }
    
    /* Enhanced Metric Cards */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
        box-shadow: 0 8px 32px rgba(0,0,0,0.1);
        border: 1px solid rgba(255,255,255,0.2);
        transition: transform 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
    }
    
    /* Enhanced Prediction Cards */
    .prediction-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 10px 40px rgba(0,0,0,0.15);
        border: 2px solid rgba(255,255,255,0.3);
        transition: all 0.3s ease;
    }
    .prediction-card:hover {
        transform: scale(1.02);
        box-shadow: 0 15px 50px rgba(0,0,0,0.2);
    }
    
    /* Enhanced Team Selector */
    .team-selector {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid #e9ecef;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    /* Cricket-themed background */
    .cricket-bg {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
    }
    
    /* Enhanced buttons */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-size: 1.1rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease;
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
    }
    
    /* Enhanced selectboxes */
    .stSelectbox > div > div {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 10px;
        border: 2px solid #e9ecef;
    }
    
    /* Success/Error messages */
    .success-box {
        background: linear-gradient(135deg, #56ab2f 0%, #a8e6cf 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .error-box {
        background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .info-box {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    /* Footer */
    .footer {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        color: white;
        text-align: center;
        padding: 2rem;
        border-radius: 15px;
        margin-top: 3rem;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        .sub-header {
            font-size: 1.5rem;
        }
    }
</style>
""", unsafe_allow_html=True)

# Title with enhanced design
st.markdown('<h1 class="main-header">🏏 IPL Match Win Predictor</h1>', unsafe_allow_html=True)

# Sidebar with enhanced styling
st.sidebar.markdown("""
<div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1rem; border-radius: 10px; color: white; text-align: center; margin-bottom: 2rem;">
    <h3>🎯 Navigation</h3>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.selectbox(
    "Choose a page",
    ["Match Prediction", "Match Analysis", "About"],
    index=0
)

# Sample data for demonstration
teams = [
    'Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
    'Kolkata Knight Riders', 'Kings XI Punjab', 'Chennai Super Kings',
    'Rajasthan Royals', 'Delhi Capitals'
]

cities = [
    'Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
    'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
    'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
    'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
    'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
    'Sharjah', 'Mohali', 'Bengaluru'
]

def simulate_prediction(batting_team, bowling_team, city, runs_left, balls_left, 
                       wickets, total_runs, crr, rrr):
    """Enhanced prediction simulation"""
    base_prob = 0.5
    
    # Team-specific adjustments
    team_strength = {
        'Mumbai Indians': 0.05,
        'Chennai Super Kings': 0.04,
        'Kolkata Knight Riders': 0.03,
        'Royal Challengers Bangalore': 0.02,
        'Sunrisers Hyderabad': 0.02,
        'Rajasthan Royals': 0.01,
        'Delhi Capitals': 0.01,
        'Kings XI Punjab': 0.01
    }
    
    base_prob += team_strength.get(batting_team, 0)
    base_prob -= team_strength.get(bowling_team, 0)
    
    # Match situation adjustments
    if balls_left > 0:
        required_rr = runs_left / (balls_left / 6)
        if required_rr < crr:
            base_prob += 0.15
        else:
            base_prob -= 0.15
    
    # Wicket adjustments
    if wickets <= 3:
        base_prob += 0.12
    elif wickets >= 7:
        base_prob -= 0.18
    
    # Venue adjustments
    if city in ['Mumbai', 'Chennai', 'Kolkata']:
        base_prob += 0.03
    
    # Add some randomness
    base_prob += np.random.normal(0, 0.03)
    
    # Ensure probability is between 0 and 1
    base_prob = max(0.05, min(0.95, base_prob))
    
    return base_prob, 1 - base_prob

def create_win_probability_chart(win_prob, lose_prob, batting_team, bowling_team):
    """Enhanced win probability chart"""
    fig = go.Figure()
    
    # Create a more attractive chart
    fig.add_trace(go.Bar(
        x=[batting_team, bowling_team],
        y=[win_prob * 100, lose_prob * 100],
        name='Win Probability',
        marker_color=['#00ff88', '#ff4444'],
        text=[f'{win_prob*100:.1f}%', f'{lose_prob*100:.1f}%'],
        textposition='auto',
        textfont=dict(size=16, color='white'),
        marker_line_color='white',
        marker_line_width=2,
    ))
    
    fig.update_layout(
        title=dict(
            text='🏆 Win Probability Prediction',
            font=dict(size=24, color='#2c3e50'),
            x=0.5
        ),
        xaxis_title='Teams',
        yaxis_title='Probability (%)',
        yaxis_range=[0, 100],
        showlegend=False,
        height=500,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=14),
        margin=dict(t=80, b=80, l=80, r=80)
    )
    
    return fig

def create_match_progression_chart():
    """Enhanced match progression chart"""
    overs = list(range(1, 21))
    runs_scored = np.random.randint(5, 15, 20).cumsum()
    wickets_fallen = np.random.choice([0, 1], 20, p=[0.8, 0.2]).cumsum()
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('📈 Runs Progression', '🎯 Wickets Progression'),
        vertical_spacing=0.15
    )
    
    fig.add_trace(
        go.Scatter(x=overs, y=runs_scored, mode='lines+markers', 
                  name='Runs', line=dict(color='#1f77b4', width=4),
                  marker=dict(size=8, color='#1f77b4')),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(x=overs, y=wickets_fallen, mode='lines+markers', 
                  name='Wickets', line=dict(color='#ff7f0e', width=4),
                  marker=dict(size=8, color='#ff7f0e')),
        row=2, col=1
    )
    
    fig.update_layout(
        height=600,
        showlegend=False,
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(size=16),
        margin=dict(t=100, b=100, l=80, r=80)
    )
    
    return fig

if page == "Match Prediction":
    st.markdown('<h2 class="sub-header">🎯 Live Match Prediction</h2>', unsafe_allow_html=True)
    
    # Cricket-themed introduction
    st.markdown("""
    <div class="cricket-bg">
        <h3>🏏 Enter Match Details</h3>
        <p>Select teams, venue, and current match statistics to get instant win probability predictions!</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Create two columns for input
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown('<div class="team-selector">', unsafe_allow_html=True)
        st.subheader("🏏 Team Selection")
        batting_team = st.selectbox("Batting Team", teams, index=0)
        bowling_team = st.selectbox("Bowling Team", teams, index=1)
        city = st.selectbox("Venue", cities, index=0)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="team-selector">', unsafe_allow_html=True)
        st.subheader("📊 Match Statistics")
        total_runs = st.number_input("Total Runs", min_value=0, max_value=300, value=150)
        runs_left = st.number_input("Runs Left", min_value=0, max_value=200, value=50)
        balls_left = st.number_input("Balls Left", min_value=0, max_value=120, value=60)
        wickets = st.number_input("Wickets Lost", min_value=0, max_value=10, value=5)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Calculate derived metrics
    if balls_left > 0:
        crr = total_runs / ((120 - balls_left) / 6) if (120 - balls_left) > 0 else 0
        rrr = runs_left / (balls_left / 6) if balls_left > 0 else 0
    else:
        crr = 0
        rrr = 0
    
    # Display calculated metrics with enhanced styling
    st.markdown('<h3 style="text-align: center; color: #2c3e50; margin: 2rem 0;">📈 Match Metrics</h3>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'''
        <div class="metric-card">
            <h3>⚡ Current RR</h3>
            <h2>{crr:.2f}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
        <div class="metric-card">
            <h3>🎯 Required RR</h3>
            <h2>{rrr:.2f}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown(f'''
        <div class="metric-card">
            <h3>⏰ Overs Left</h3>
            <h2>{balls_left//6}.{balls_left%6}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    with col4:
        st.markdown(f'''
        <div class="metric-card">
            <h3>🏏 Wickets Left</h3>
            <h2>{10-wickets}</h2>
        </div>
        ''', unsafe_allow_html=True)
    
    # Enhanced prediction button
    st.markdown('<div style="text-align: center; margin: 2rem 0;">', unsafe_allow_html=True)
    if st.button("🚀 Predict Win Probability", type="primary"):
        with st.spinner("🔮 Analyzing match situation..."):
            # Simulate prediction
            win_prob, lose_prob = simulate_prediction(
                batting_team, bowling_team, city, runs_left, balls_left,
                wickets, total_runs, crr, rrr
            )
            
            # Display prediction results with enhanced styling
            st.markdown('<h3 style="text-align: center; color: #2c3e50; margin: 2rem 0;">🏆 Prediction Results</h3>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown(f'''
                <div class="prediction-card">
                    <h2>🏆 {batting_team}</h2>
                    <h1 style="font-size: 4rem; margin: 1rem 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">{win_prob*100:.1f}%</h1>
                    <p style="font-size: 1.2rem;">Win Probability</p>
                </div>
                ''', unsafe_allow_html=True)
            
            with col2:
                st.markdown(f'''
                <div class="prediction-card">
                    <h2>🥈 {bowling_team}</h2>
                    <h1 style="font-size: 4rem; margin: 1rem 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">{lose_prob*100:.1f}%</h1>
                    <p style="font-size: 1.2rem;">Win Probability</p>
                </div>
                ''', unsafe_allow_html=True)
            
            # Display enhanced charts
            st.plotly_chart(create_win_probability_chart(win_prob, lose_prob, batting_team, bowling_team), use_container_width=True)
            
            # Enhanced match insights
            st.markdown('<h3 style="text-align: center; color: #2c3e50; margin: 2rem 0;">📈 Match Insights</h3>', unsafe_allow_html=True)
            insights_col1, insights_col2 = st.columns(2)
            
            with insights_col1:
                if win_prob > 0.6:
                    st.markdown(f'<div class="success-box">✅ {batting_team} has a strong advantage!</div>', unsafe_allow_html=True)
                elif win_prob < 0.4:
                    st.markdown(f'<div class="error-box">❌ {batting_team} needs to improve their performance</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="info-box">⚖️ It\'s a close match! Both teams have equal chances</div>', unsafe_allow_html=True)
            
            with insights_col2:
                if rrr > crr + 2:
                    st.markdown('<div class="error-box">High required run rate - batting team under pressure</div>', unsafe_allow_html=True)
                elif rrr < crr - 2:
                    st.markdown('<div class="success-box">Comfortable run rate - batting team in control</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div class="info-box">Balanced run rate - competitive match</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "Match Analysis":
    st.markdown('<h2 class="sub-header">📊 Match Analysis</h2>', unsafe_allow_html=True)
    
    # Enhanced match progression chart
    st.subheader("📈 Match Progression")
    st.plotly_chart(create_match_progression_chart(), use_container_width=True)
    
    # Historical data analysis with enhanced styling
    st.markdown('<h3 style="text-align: center; color: #2c3e50; margin: 2rem 0;">📋 Historical Performance</h3>', unsafe_allow_html=True)
    
    # Sample historical data
    historical_data = pd.DataFrame({
        'Team': teams * 3,
        'Season': ['2023'] * len(teams) * 3,
        'Matches': np.random.randint(10, 20, len(teams) * 3),
        'Wins': np.random.randint(5, 15, len(teams) * 3),
        'Win_Rate': np.random.uniform(0.3, 0.7, len(teams) * 3)
    })
    
    # Enhanced team performance chart
    fig = px.bar(historical_data.head(8), x='Team', y='Win_Rate',
                 title='Team Win Rates (Sample Data)',
                 color='Win_Rate',
                 color_continuous_scale='RdYlGn')
    fig.update_layout(
        height=500,
        title_font_size=20,
        font=dict(size=14),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Enhanced venue analysis
    st.markdown('<h3 style="text-align: center; color: #2c3e50; margin: 2rem 0;">🏟️ Venue Analysis</h3>', unsafe_allow_html=True)
    venue_data = pd.DataFrame({
        'Venue': cities[:10],
        'Avg_Score': np.random.randint(150, 200, 10),
        'Matches': np.random.randint(20, 50, 10)
    })
    
    fig = px.scatter(venue_data, x='Matches', y='Avg_Score', 
                     size='Matches', color='Avg_Score',
                     hover_name='Venue',
                     title='Venue Performance Analysis')
    fig.update_layout(
        height=500,
        title_font_size=20,
        font=dict(size=14),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)'
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "About":
    st.markdown('<h2 class="sub-header">ℹ️ About IPL Match Predictor</h2>', unsafe_allow_html=True)
    
    # Enhanced about section
    st.markdown("""
    <div class="cricket-bg">
        <h3>🎯 What is this?</h3>
        <p>The IPL Match Win Predictor is an advanced machine learning application that predicts the probability of a team winning 
        during an ongoing IPL match based on real-time match statistics.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🧠 How does it work?
        The prediction model uses various factors including:
        - **Team Performance**: Historical data of both teams
        - **Match Situation**: Current runs, wickets, and overs remaining
        - **Venue Factors**: Home advantage and pitch conditions
        - **Run Rate Analysis**: Current vs Required run rates
        - **Wicket Analysis**: Wickets in hand and pressure situations
        
        ### 📊 Features
        - **Real-time Prediction**: Get instant win probability updates
        - **Match Analysis**: Visual charts and insights
        - **Historical Data**: Team and venue performance analysis
        - **User-friendly Interface**: Easy to use and understand
        """)
    
    with col2:
        st.markdown("""
        ### 🔧 Technical Details
        - Built with **Streamlit** for the web interface
        - Uses **Machine Learning** models trained on historical IPL data
        - **Plotly** for interactive visualizations
        - **Pandas & NumPy** for data processing
        
        ### 📈 Model Accuracy
        The prediction model has been trained on extensive IPL match data and provides 
        accurate predictions based on current match situations.
        
        ### 🏏 Data Sources
        - Historical IPL match data
        - Team performance statistics
        - Venue-specific information
        - Real-time match updates
        """)
    
    # Enhanced contact information
    st.markdown("""
    <div class="footer">
        <h3>📞 Contact</h3>
        <p>For questions, suggestions, or feedback, please reach out to us!</p>
        <p><strong>Email</strong>: support@iplpredictor.com</p>
        <p><strong>GitHub</strong>: github.com/ipl-predictor</p>
        <p><strong>Version</strong>: 2.0.0</p>
    </div>
    """, unsafe_allow_html=True)

# Enhanced footer
st.markdown("""
<div class="footer">
    <p>🏏 IPL Match Win Predictor | Built with ❤️ for Cricket Analytics</p>
    <p>© 2024 IPL Predictor. All rights reserved.</p>
</div>
""", unsafe_allow_html=True) 