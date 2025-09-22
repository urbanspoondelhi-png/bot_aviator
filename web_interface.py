#!/usr/bin/env python3
"""
Web Interface for Ace Aviator Bot
Simple Flask web app to display predictions
"""

from flask import Flask, render_template, jsonify, request
import json
import datetime
from aviator_bot import AviatorPredictor
import threading
import time

app = Flask(__name__)
predictor = AviatorPredictor()

# Initialize with some sample data
def initialize_sample_data():
    """Initialize with sample historical data"""
    import random
    for _ in range(30):
        rand = random.random()
        if rand < 0.5:
            multiplier = round(random.uniform(1.0, 2.5), 2)
        elif rand < 0.8:
            multiplier = round(random.uniform(2.5, 6.0), 2)
        else:
            multiplier = round(random.uniform(6.0, 25.0), 2)
        predictor.add_result(multiplier)

initialize_sample_data()

@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/prediction')
def get_prediction():
    """Get current prediction"""
    prediction = predictor.predict_next_round()
    return jsonify(prediction)

@app.route('/api/add_result', methods=['POST'])
def add_result():
    """Add a game result"""
    try:
        data = request.get_json()
        multiplier = float(data['multiplier'])
        
        if multiplier < 1.0:
            return jsonify({'error': 'Invalid multiplier'}), 400
        
        predictor.add_result(multiplier)
        return jsonify({'success': True, 'message': f'Added result: {multiplier}x'})
    
    except (ValueError, KeyError):
        return jsonify({'error': 'Invalid input'}), 400

@app.route('/api/statistics')
def get_statistics():
    """Get bot statistics"""
    stats = predictor.get_statistics()
    return jsonify(stats)

@app.route('/api/history')
def get_history():
    """Get recent history"""
    history = predictor.history[-20:]  # Last 20 games
    return jsonify(history)

if __name__ == '__main__':
    print("🚀 Starting Ace Aviator Bot Web Interface...")
    print("🌐 Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
