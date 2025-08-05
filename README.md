# 🏏 IPL Match Win Predictor

A modern web application that predicts the probability of a team winning during an ongoing IPL match using machine learning and real-time match statistics.

## 🎯 Features

- **Real-time Prediction**: Get instant win probability updates based on current match situation
- **Interactive UI**: Beautiful, responsive web interface built with Streamlit
- **Match Analysis**: Visual charts and insights for match progression
- **Historical Data**: Team and venue performance analysis
- **Multi-page Navigation**: Easy navigation between different features

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ipl-match-predictor
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser**
   Navigate to `http://localhost:8501` to access the application

## 📊 How to Use

### 1. Match Prediction Page
- Select the batting and bowling teams
- Choose the venue/city
- Enter current match statistics:
  - Total runs scored
  - Runs left to chase
  - Balls remaining
  - Wickets lost
- Click "Predict Win Probability" to get instant predictions

### 2. Match Analysis Page
- View match progression charts
- Analyze historical team performance
- Explore venue-specific statistics

### 3. About Page
- Learn about the application
- Understand the prediction methodology
- Find contact information

## 🧠 Prediction Model

The application uses a machine learning model trained on historical IPL data to predict win probabilities based on:

- **Team Performance**: Historical win rates and head-to-head records
- **Match Situation**: Current runs, wickets, and overs remaining
- **Venue Factors**: Home advantage and pitch conditions
- **Run Rate Analysis**: Current vs Required run rates
- **Wicket Analysis**: Wickets in hand and pressure situations

## 🛠️ Technical Stack

- **Frontend**: Streamlit
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly
- **Machine Learning**: Scikit-learn
- **Styling**: Custom CSS

## 📁 Project Structure

```
ipl-match-predictor/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
├── ipl.ipynb          # Original Jupyter notebook with model
└── data/              # Data files (if any)
    ├── deliveries.csv
    └── matches.csv
```

## 🔧 Customization

### Adding New Teams
Edit the `teams` list in `app.py`:
```python
teams = [
    'Your New Team',
    # ... existing teams
]
```

### Adding New Venues
Edit the `cities` list in `app.py`:
```python
cities = [
    'Your New Venue',
    # ... existing venues
]
```

### Modifying Prediction Logic
Update the `simulate_prediction()` function in `app.py` to integrate with your trained model.

## 📈 Model Integration

To integrate with the actual trained model from the Jupyter notebook:

1. **Export the model** from the notebook:
   ```python
   import pickle
   with open('ipl_model.pkl', 'wb') as f:
       pickle.dump(pipe, f)
   ```

2. **Load the model** in the app:
   ```python
   with open('ipl_model.pkl', 'rb') as f:
       model = pickle.load(f)
   ```

3. **Replace the simulation** with actual predictions:
   ```python
   def predict_win_probability(features):
       return model.predict_proba(features)
   ```

## 🎨 UI Customization

The application uses custom CSS for styling. You can modify the appearance by editing the CSS in the `st.markdown()` section of `app.py`.

## 📱 Responsive Design

The application is designed to work on:
- Desktop computers
- Tablets
- Mobile devices

## 🔒 Security Notes

- The current version uses simulated predictions
- For production use, ensure proper data validation
- Consider adding authentication for sensitive data

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

For questions, suggestions, or feedback:
- **Email**: support@iplpredictor.com
- **GitHub**: Create an issue in the repository

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- IPL for providing the data
- Streamlit for the amazing web framework
- Plotly for interactive visualizations
- The cricket analytics community

---

**🏏 Built with ❤️ for Cricket Analytics**

*© 2024 IPL Match Win Predictor. All rights reserved.* 