# 🚀 IPL Match Win Predictor - Setup Guide

## 📁 Files Created

I've created a complete web application for your IPL match prediction model. Here's what has been set up:

### Core Application Files
- **`app.py`** - Main Streamlit web application with beautiful UI
- **`requirements.txt`** - Python dependencies
- **`README.md`** - Comprehensive documentation

### Helper Files
- **`model_integration.py`** - Script to integrate your actual trained model
- **`run_app.bat`** - Windows batch file to run the app easily
- **`run_app.sh`** - Linux/Mac shell script to run the app easily

## 🎯 Features of the Web App

### 1. **Match Prediction Page**
- Team selection (batting vs bowling)
- Venue selection
- Real-time match statistics input
- Instant win probability predictions
- Beautiful visualizations with Plotly
- Match insights and analysis

### 2. **Match Analysis Page**
- Match progression charts
- Historical team performance
- Venue analysis
- Interactive visualizations

### 3. **About Page**
- Application information
- Technical details
- Contact information

## 🚀 Quick Start

### Option 1: Windows Users
1. Double-click `run_app.bat`
2. Wait for dependencies to install
3. Browser will open automatically

### Option 2: Linux/Mac Users
1. Open terminal in the project folder
2. Run: `./run_app.sh`
3. Browser will open automatically

### Option 3: Manual Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Run the app: `streamlit run app.py`
3. Open browser to `http://localhost:8501`

## 🔧 Integration with Your Model

The current app uses simulated predictions. To integrate your actual trained model:

1. **Export your model** from the Jupyter notebook:
   ```python
   import pickle
   with open('ipl_model.pkl', 'wb') as f:
       pickle.dump(pipe, f)
   ```

2. **Update the prediction function** in `app.py`:
   ```python
   # Replace the simulate_prediction function with:
   def predict_with_model(batting_team, bowling_team, city, runs_left, balls_left, 
                         wickets, total_runs, crr, rrr):
       # Load your model
       with open('ipl_model.pkl', 'rb') as f:
           model = pickle.load(f)
       
       # Prepare features
       features = pd.DataFrame({
           'batting_team': [batting_team],
           'bowling_team': [bowling_team],
           'city': [city],
           'runs_left': [runs_left],
           'balls_left': [balls_left],
           'wickets': [wickets],
           'total_runs_x': [total_runs],
           'crr': [crr],
           'rrr': [rrr]
       })
       
       # Make prediction
       probabilities = model.predict_proba(features)
       return probabilities[0][1], probabilities[0][0]
   ```

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Modern Styling**: Custom CSS with gradients and animations
- **Interactive Charts**: Plotly visualizations
- **Real-time Updates**: Instant predictions and insights
- **User-friendly**: Intuitive navigation and clear instructions

## 📊 What the App Predicts

Based on your model, the app predicts win probability using:
- Batting team vs Bowling team
- Venue/city factors
- Current match situation (runs, wickets, overs)
- Run rate analysis (current vs required)
- Historical performance data

## 🔍 How to Use

1. **Select Teams**: Choose batting and bowling teams
2. **Choose Venue**: Select the match venue
3. **Enter Statistics**: Input current match data
4. **Get Prediction**: Click to see win probabilities
5. **View Analysis**: Explore charts and insights

## 🛠️ Customization Options

- **Add New Teams**: Edit the `teams` list in `app.py`
- **Add New Venues**: Edit the `cities` list in `app.py`
- **Modify Styling**: Edit the CSS in `app.py`
- **Add Features**: Extend the app with new pages or functionality

## 📱 Browser Compatibility

The app works on:
- Chrome, Firefox, Safari, Edge
- Mobile browsers
- All modern web browsers

## 🎉 Ready to Use!

Your IPL Match Win Predictor is now ready! The web interface provides a professional, user-friendly way to showcase your prediction model. Users can easily input match data and get instant predictions with beautiful visualizations.

---

**🏏 Enjoy your new IPL Match Win Predictor!** 