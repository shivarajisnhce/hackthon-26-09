# Flight Delay Prediction API
# This Flask API serves a machine learning model to predict flight delays
# based on day of week and destination airport

import pickle
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load the trained model
try:
    with open('model.pkl', 'rb') as f:
        model = pickle.load(f)
    print("Model loaded successfully!")
except FileNotFoundError:
    print("Error: model.pkl not found!")
    model = None

# Load airports data
try:
    airports_df = pd.read_csv('airports.csv')
    print("Airports data loaded successfully!")
except FileNotFoundError:
    print("Error: airports.csv not found!")
    airports_df = None

@app.route('/predict', methods=['GET'])
def predict():
    """Predict flight delay probability based on day of week and airport ID"""
    try:
        # Get parameters from request
        day_of_week = int(request.args.get('day_of_week'))
        airport_id = int(request.args.get('airport_id'))
        
        # Make prediction
        if model is None:
            return jsonify({'error': 'Model not loaded'}), 500
            
        prediction_proba = model.predict_proba([[day_of_week, airport_id]])[0]
        
        # Return prediction probabilities
        return jsonify({
            'certainty': float(prediction_proba[0]),  # No delay probability
            'delay': float(prediction_proba[1])       # Delay probability
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/airports', methods=['GET'])
def get_airports():
    """Get list of all airports sorted alphabetically"""
    try:
        if airports_df is None:
            return jsonify({'error': 'Airports data not loaded'}), 500
            
        # Convert to list of dictionaries
        airports_list = airports_df.to_dict('records')
        
        return jsonify(airports_list)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'airports_loaded': airports_df is not None
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
