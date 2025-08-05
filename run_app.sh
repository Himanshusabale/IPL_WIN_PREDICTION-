#!/bin/bash

echo "Starting IPL Match Win Predictor..."
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt
echo ""
echo "Starting the application..."
streamlit run app.py 