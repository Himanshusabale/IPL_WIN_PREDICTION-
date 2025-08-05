"""
Model Integration Helper Script
This script helps integrate the actual trained model from the Jupyter notebook into the Streamlit app.
"""

import pandas as pd
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LogisticRegression
import pickle

def create_model_pipeline():
    """
    Create the same model pipeline as in the Jupyter notebook
    """
    # Define the transformer for categorical variables
    trf = OneHotEncoder(sparse=False, drop='first')
    
    # Create the pipeline
    pipe = Pipeline([
        ('step1', trf),
        ('step2', LogisticRegression(solver='liblinear'))
    ])
    
    return pipe

def prepare_features(batting_team, bowling_team, city, runs_left, balls_left, 
                    wickets, total_runs, crr, rrr):
    """
    Prepare features in the same format as the training data
    """
    # Create a DataFrame with the input features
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
    
    return features

def train_and_save_model():
    """
    Train the model and save it for use in the Streamlit app
    Note: This is a placeholder. In practice, you would load your actual training data
    """
    print("Training model...")
    
    # Create the pipeline
    pipe = create_model_pipeline()
    
    # In practice, you would load your actual training data here
    # For now, we'll create some dummy data for demonstration
    print("Note: This is using dummy data. Replace with your actual training data.")
    
    # Create dummy training data
    np.random.seed(42)
    n_samples = 1000
    
    teams = ['Sunrisers Hyderabad', 'Mumbai Indians', 'Royal Challengers Bangalore',
             'Kolkata Knight Riders', 'Kings XI Punjab', 'Chennai Super Kings',
             'Rajasthan Royals', 'Delhi Capitals']
    
    cities = ['Hyderabad', 'Bangalore', 'Mumbai', 'Chennai', 'Kolkata', 'Delhi']
    
    # Generate dummy features
    X_train = pd.DataFrame({
        'batting_team': np.random.choice(teams, n_samples),
        'bowling_team': np.random.choice(teams, n_samples),
        'city': np.random.choice(cities, n_samples),
        'runs_left': np.random.randint(0, 200, n_samples),
        'balls_left': np.random.randint(0, 120, n_samples),
        'wickets': np.random.randint(0, 11, n_samples),
        'total_runs_x': np.random.randint(50, 250, n_samples),
        'crr': np.random.uniform(5, 12, n_samples),
        'rrr': np.random.uniform(5, 15, n_samples)
    })
    
    # Generate dummy target (win/lose)
    y_train = np.random.choice([0, 1], n_samples, p=[0.5, 0.5])
    
    # Fit the model
    pipe.fit(X_train, y_train)
    
    # Save the model
    with open('ipl_model.pkl', 'wb') as f:
        pickle.dump(pipe, f)
    
    print("Model saved as 'ipl_model.pkl'")
    return pipe

def load_model():
    """
    Load the trained model
    """
    try:
        with open('ipl_model.pkl', 'rb') as f:
            model = pickle.load(f)
        print("Model loaded successfully")
        return model
    except FileNotFoundError:
        print("Model file not found. Please train the model first.")
        return None

def predict_win_probability(model, features):
    """
    Make prediction using the trained model
    """
    if model is None:
        print("No model available")
        return None, None
    
    try:
        # Get prediction probabilities
        probabilities = model.predict_proba(features)
        
        # Return win and lose probabilities
        win_prob = probabilities[0][1]  # Probability of winning
        lose_prob = probabilities[0][0]  # Probability of losing
        
        return win_prob, lose_prob
    
    except Exception as e:
        print(f"Error making prediction: {e}")
        return None, None

def example_usage():
    """
    Example of how to use the model integration
    """
    print("=== IPL Model Integration Example ===\n")
    
    # Train and save the model
    model = train_and_save_model()
    
    # Load the model
    loaded_model = load_model()
    
    if loaded_model is not None:
        # Example prediction
        features = prepare_features(
            batting_team='Mumbai Indians',
            bowling_team='Chennai Super Kings',
            city='Mumbai',
            runs_left=50,
            balls_left=60,
            wickets=5,
            total_runs=150,
            crr=7.5,
            rrr=10.0
        )
        
        win_prob, lose_prob = predict_win_probability(loaded_model, features)
        
        if win_prob is not None:
            print(f"Prediction Results:")
            print(f"Mumbai Indians Win Probability: {win_prob:.2%}")
            print(f"Chennai Super Kings Win Probability: {lose_prob:.2%}")

if __name__ == "__main__":
    example_usage() 