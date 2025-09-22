#!/usr/bin/env python3
"""
Demo script to show Aviator Bot predictions
This script demonstrates the prediction functionality without requiring Flask
"""

import json
import time
from aviator_bot import AviatorPredictor

def print_banner():
    """Print a nice banner"""
    print("=" * 60)
    print("🚀 ACE AVIATOR BOT - PREDICTION DEMO")
    print("=" * 60)
    print("This demo shows how the prediction system works!")
    print("Note: This is for educational purposes only.")
    print("=" * 60)

def print_prediction(prediction):
    """Print prediction in a nice format"""
    print("\n🔮 NEXT ROUND PREDICTION")
    print("-" * 40)
    print(f"📊 Predicted Range: {prediction['predicted_range']}")
    print(f"🎯 Suggested Cashout: {prediction['suggested_cashout']}x")
    print(f"⚡ Confidence: {prediction['confidence']*100:.1f}%")
    print(f"🚨 Risk Level: {prediction['risk_level'].upper()}")
    print(f"💡 Recommendation: {prediction['analysis']['recommendation']}")
    
    # Show pattern analysis if available
    analysis = prediction['analysis']
    if analysis['pattern'] != 'insufficient_data':
        print(f"\n📈 Pattern Analysis:")
        print(f"   • Pattern Type: {analysis['pattern']}")
        print(f"   • Average Multiplier: {analysis['avg_multiplier']}x")
        print(f"   • Recent Low (<2x): {analysis['low_count']}/20")
        print(f"   • Recent Medium (2-5x): {analysis['medium_count']}/20")
        print(f"   • Recent High (>5x): {analysis['high_count']}/20")

def simulate_game_session():
    """Simulate a game session with predictions"""
    predictor = AviatorPredictor()
    
    print_banner()
    
    # Add some sample historical data
    print("📊 Loading sample historical data...")
    import random
    sample_results = [
        1.23, 2.45, 1.89, 3.67, 1.45, 2.12, 4.56, 1.78, 2.34, 1.67,
        3.45, 2.89, 1.34, 5.67, 2.23, 1.89, 3.12, 2.67, 1.45, 4.23,
        2.56, 1.78, 3.89, 2.12, 1.67, 6.78, 2.34, 1.89, 3.45, 2.67
    ]
    
    for result in sample_results:
        predictor.add_result(result)
    
    print(f"✅ Loaded {len(sample_results)} historical results!")
    
    # Show initial statistics
    stats = predictor.get_statistics()
    print(f"\n📊 Current Statistics:")
    print(f"   • Games Analyzed: {stats['total_games_analyzed']}")
    print(f"   • Bot is ready to make predictions!")
    
    # Generate and show predictions for next few rounds
    for round_num in range(1, 6):
        print(f"\n{'='*60}")
        print(f"🎮 ROUND {round_num} PREDICTION")
        print(f"{'='*60}")
        
        # Get prediction
        prediction = predictor.predict_next_round()
        print_prediction(prediction)
        
        # Simulate waiting for round to start
        print(f"\n⏳ Waiting for round {round_num} to start...")
        time.sleep(2)
        
        # Simulate game result
        rand = random.random()
        if rand < 0.4:  # 40% chance of low multiplier
            result = round(random.uniform(1.0, 2.5), 2)
        elif rand < 0.8:  # 40% chance of medium multiplier
            result = round(random.uniform(2.5, 6.0), 2)
        else:  # 20% chance of high multiplier
            result = round(random.uniform(6.0, 20.0), 2)
        
        print(f"🎯 ACTUAL RESULT: {result}x")
        
        # Check if prediction was successful
        if prediction['suggested_cashout'] <= result:
            print("✅ PREDICTION SUCCESS! 🎉")
            predictor.correct_predictions += 1
        else:
            print("❌ PREDICTION FAILED 😔")
        
        predictor.total_predictions += 1
        predictor.prediction_accuracy = (
            predictor.correct_predictions / predictor.total_predictions * 100
        )
        
        # Add result to history for next prediction
        predictor.add_result(result)
        
        # Show updated accuracy
        print(f"📈 Current Accuracy: {predictor.prediction_accuracy:.1f}% ({predictor.correct_predictions}/{predictor.total_predictions})")
        
        if round_num < 5:
            print(f"\n⏭️ Preparing next prediction...")
            time.sleep(1)
    
    # Final statistics
    print(f"\n{'='*60}")
    print("🏁 DEMO SESSION COMPLETED!")
    print(f"{'='*60}")
    
    final_stats = predictor.get_statistics()
    print(f"📊 Final Statistics:")
    print(f"   • Total Games Analyzed: {final_stats['total_games_analyzed']}")
    print(f"   • Predictions Made: {final_stats['total_predictions']}")
    print(f"   • Correct Predictions: {final_stats['correct_predictions']}")
    print(f"   • Final Accuracy: {final_stats['prediction_accuracy']}%")
    
    print(f"\n🎯 The bot is now ready to make real predictions!")
    print(f"💡 To use with real data, run: python aviator_bot.py")
    print(f"🌐 For web interface, run: python web_interface.py")

def main():
    """Main function"""
    try:
        simulate_game_session()
    except KeyboardInterrupt:
        print(f"\n\n🛑 Demo stopped by user.")
    except Exception as e:
        print(f"\n❌ Error: {e}")
    
    print(f"\n👋 Thanks for trying Ace Aviator Bot!")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
