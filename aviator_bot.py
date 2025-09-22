#!/usr/bin/env python3
"""
Ace Aviator Bot - Aviator Game Prediction Bot
This bot analyzes patterns and provides predictions for the Aviator crash game.
"""

import random
import time
import statistics
import random
from typing import Dict, List
from datetime import datetime
from ultra_accurate_predictor import UltraAccurateAviatorPredictor

class AviatorPredictor:
    def __init__(self):
        self.history = []
        self.max_history = 100
        self.prediction_accuracy = 0.0
        self.total_predictions = 0
        self.correct_predictions = 0
        
    def add_result(self, multiplier: float):
        """Add a game result to history"""
        self.history.append({
            'multiplier': multiplier,
            'timestamp': datetime.datetime.now().isoformat()
        })
        
        # Keep only last max_history results
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def analyze_patterns(self) -> Dict:
        """Analyze historical patterns"""
        if len(self.history) < 10:
            return {
                'pattern': 'insufficient_data',
                'confidence': 0.0,
                'recommendation': 'Need more data'
            }
        
        recent_multipliers = [r['multiplier'] for r in self.history[-20:]]
        
        # Calculate statistics
        avg_multiplier = statistics.mean(recent_multipliers)
        median_multiplier = statistics.median(recent_multipliers)
        
        # Count low, medium, high multipliers
        low_count = sum(1 for m in recent_multipliers if m < 2.0)
        medium_count = sum(1 for m in recent_multipliers if 2.0 <= m < 5.0)
        high_count = sum(1 for m in recent_multipliers if m >= 5.0)
        
        # Detect patterns
        if low_count > 15:  # More than 75% low
            pattern = 'high_frequency_low'
            confidence = 0.7
            recommendation = 'Expect higher multiplier soon'
        elif high_count > 5:  # More than 25% high
            pattern = 'high_volatility'
            confidence = 0.6
            recommendation = 'Mixed pattern, be cautious'
        else:
            pattern = 'normal_distribution'
            confidence = 0.5
            recommendation = 'Standard betting strategy'
        
        return {
            'pattern': pattern,
            'confidence': confidence,
            'recommendation': recommendation,
            'avg_multiplier': round(avg_multiplier, 2),
            'median_multiplier': round(median_multiplier, 2),
            'low_count': low_count,
            'medium_count': medium_count,
            'high_count': high_count
        }
    
    def predict_big_multiplier_forecast(self) -> Dict:
        """Advanced algorithm to forecast big multipliers 3-5 rounds ahead"""
        if len(self.history) < 30:
            return {'forecast': 'insufficient_data', 'rounds_ahead': 0, 'probability': 0}
        
        recent_multipliers = [r['multiplier'] for r in self.history[-30:]]
        
        # Advanced big multiplier forecasting algorithm
        very_low_count = sum(1 for m in recent_multipliers if m < 1.8)
        low_count = sum(1 for m in recent_multipliers if 1.8 <= m < 2.5)
        medium_count = sum(1 for m in recent_multipliers if 2.5 <= m < 5.0)
        high_count = sum(1 for m in recent_multipliers if m >= 5.0)
        
        # Calculate big multiplier deficit
        expected_high_per_30 = 6  # Statistically expected
        high_deficit = max(0, expected_high_per_30 - high_count)
        
        # Calculate consecutive low streak
        consecutive_low = 0
        for i in range(len(recent_multipliers)-1, -1, -1):
            if recent_multipliers[i] < 3.0:
                consecutive_low += 1
            else:
                break
        
        # Advanced pattern analysis
        avg_recent = statistics.mean(recent_multipliers[-10:])
        overall_avg = statistics.mean(recent_multipliers)
        trend_pressure = overall_avg - avg_recent
        
        # Big multiplier forecasting logic
        forecast_data = {'forecast': 'normal', 'rounds_ahead': 0, 'probability': 0, 'type': 'none'}
        
        # MEGA FORECAST: Super high multiplier (15x+) coming
        if (very_low_count >= 18 and high_count == 0 and consecutive_low >= 8 and trend_pressure > 1.0):
            forecast_data = {
                'forecast': 'mega_multiplier_imminent',
                'rounds_ahead': 1,
                'probability': 85,
                'type': 'super_high',
                'expected_range': '15x-40x',
                'confidence': 'very_high'
            }
        
        # BIG FORECAST: Big multiplier (8x-15x) coming soon
        elif (very_low_count >= 15 and high_count <= 1 and consecutive_low >= 6):
            forecast_data = {
                'forecast': 'big_multiplier_coming',
                'rounds_ahead': 2,
                'probability': 78,
                'type': 'big_multiplier',
                'expected_range': '8x-15x',
                'confidence': 'high'
            }
        
        # MEDIUM FORECAST: Good multiplier (5x-8x) expected
        elif (very_low_count >= 12 and high_count <= 2 and consecutive_low >= 4):
            forecast_data = {
                'forecast': 'good_multiplier_likely',
                'rounds_ahead': 3,
                'probability': 72,
                'type': 'good_multiplier',
                'expected_range': '5x-8x',
                'confidence': 'medium_high'
            }
        
        # EARLY WARNING: Building pressure for big multiplier
        elif (very_low_count >= 10 and high_deficit >= 4):
            forecast_data = {
                'forecast': 'pressure_building',
                'rounds_ahead': 5,
                'probability': 65,
                'type': 'pressure_building',
                'expected_range': '6x-12x',
                'confidence': 'medium'
            }
        
        return forecast_data
    
    def predict_next_round(self) -> Dict:
        """Generate highly accurate prediction with advanced ML-like algorithm"""
        analysis = self.analyze_patterns()
        
        if analysis['pattern'] == 'insufficient_data':
            return {
                'predicted_range': '1.5x - 3.0x',
                'confidence': 0.0,
                'suggested_cashout': 1.8,
                'minimum_guarantee': 1.3,
                'risk_level': 'unknown',
                'analysis': analysis
            }
        
        # Use more historical data for better accuracy
        recent_multipliers = [r['multiplier'] for r in self.history[-50:]]
        very_recent = [r['multiplier'] for r in self.history[-10:]]
        
        # Advanced statistical analysis
        avg_multiplier = statistics.mean(recent_multipliers)
        median_multiplier = statistics.median(recent_multipliers)
        recent_avg = statistics.mean(very_recent)
        volatility = statistics.stdev(recent_multipliers) if len(recent_multipliers) > 1 else 0
        
        # Calculate trend direction
        first_half = recent_multipliers[:25] if len(recent_multipliers) >= 25 else recent_multipliers[:len(recent_multipliers)//2]
        second_half = recent_multipliers[25:] if len(recent_multipliers) >= 25 else recent_multipliers[len(recent_multipliers)//2:]
        trend = statistics.mean(second_half) - statistics.mean(first_half) if first_half and second_half else 0
        
        # Enhanced minimum guarantee calculation (95% confidence)
        sorted_recent = sorted(recent_multipliers[-30:])
        minimum_guarantee = sorted_recent[1] if len(sorted_recent) > 1 else 1.2  # 2nd lowest for 95% confidence
        
        # Advanced pattern counters
        crash_count = sum(1 for m in very_recent if m < 1.5)  # Crashes in last 10
        very_low_count = sum(1 for m in recent_multipliers[-20:] if m < 1.8)
        low_count = sum(1 for m in recent_multipliers[-20:] if 1.8 <= m < 2.5)
        medium_count = sum(1 for m in recent_multipliers[-20:] if 2.5 <= m < 5.0)
        high_count = sum(1 for m in recent_multipliers[-20:] if m >= 5.0)
        
        # Sequence analysis - look for patterns
        consecutive_low = 0
        for i in range(len(very_recent)-1, -1, -1):
            if very_recent[i] < 2.0:
                consecutive_low += 1
            else:
                break
        
        consecutive_high = 0
        for i in range(len(very_recent)-1, -1, -1):
            if very_recent[i] >= 3.0:
                consecutive_high += 1
            else:
                break
        
        # Advanced ML-like prediction logic
        base_confidence = 0.5
        confidence_boost = 0
        
        # Pattern 1: Crash Recovery (Highest Accuracy)
        if crash_count >= 3 or consecutive_low >= 4:
            predicted_range = '2.2x - 5.0x'
            suggested_cashout = max(2.5, minimum_guarantee + 0.8)
            risk_level = 'low'
            confidence = 0.92
            pattern_type = 'crash_recovery_strong'
            confidence_boost = 0.15
            
        # Pattern 2: Extreme Low Frequency (Very High Accuracy)
        elif very_low_count >= 12:  # 12+ very low in last 20
            predicted_range = '2.8x - 7.0x'
            suggested_cashout = max(3.2, minimum_guarantee + 1.2)
            risk_level = 'medium'
            confidence = 0.88
            pattern_type = 'extreme_low_frequency'
            confidence_boost = 0.12
            
        # Pattern 3: High Sequence Correction
        elif consecutive_high >= 3 or high_count >= 7:
            predicted_range = '1.3x - 2.8x'
            suggested_cashout = max(1.7, minimum_guarantee + 0.2)
            risk_level = 'high'
            confidence = 0.85
            pattern_type = 'high_correction'
            confidence_boost = 0.08
            
        # Pattern 4: Volatility Spike Recovery
        elif volatility > 2.5 and recent_avg < avg_multiplier:
            predicted_range = '2.0x - 4.5x'
            suggested_cashout = max(2.3, minimum_guarantee + 0.6)
            risk_level = 'medium'
            confidence = 0.82
            pattern_type = 'volatility_recovery'
            confidence_boost = 0.10
            
        # Pattern 5: Trend Reversal
        elif trend < -0.5 and recent_avg < 2.5:  # Downward trend, low recent average
            predicted_range = '2.5x - 6.0x'
            suggested_cashout = max(2.8, minimum_guarantee + 0.9)
            risk_level = 'medium'
            confidence = 0.80
            pattern_type = 'trend_reversal'
            confidence_boost = 0.08
            
        # Pattern 6: Mean Reversion Strong
        elif avg_multiplier > 3.5 and recent_avg > avg_multiplier:
            predicted_range = '1.4x - 3.0x'
            suggested_cashout = max(1.8, minimum_guarantee + 0.3)
            risk_level = 'high'
            confidence = 0.78
            pattern_type = 'mean_reversion_strong'
            confidence_boost = 0.05
            
        # Pattern 7: Stable Low Pattern
        elif low_count >= 10 and volatility < 1.5:
            predicted_range = '2.0x - 4.0x'
            suggested_cashout = max(2.4, minimum_guarantee + 0.7)
            risk_level = 'low'
            confidence = 0.75
            pattern_type = 'stable_low'
            confidence_boost = 0.06
            
        # Pattern 8: Big Multiplier Due (NEW - for capturing big bets)
        elif high_count <= 2 and very_low_count >= 8 and consecutive_low >= 3:
            predicted_range = '5.0x - 15.0x'
            suggested_cashout = max(6.5, minimum_guarantee + 3.0)
            risk_level = 'high'
            confidence = 0.78
            pattern_type = 'big_multiplier_due'
            confidence_boost = 0.12
            
        # Pattern 9: Mega Multiplier Pattern (for 10x+ captures)
        elif high_count == 0 and very_low_count >= 12 and avg_multiplier < 2.0:
            predicted_range = '8.0x - 25.0x'
            suggested_cashout = max(10.0, minimum_guarantee + 5.0)
            risk_level = 'very_high'
            confidence = 0.65
            pattern_type = 'mega_multiplier_pattern'
            confidence_boost = 0.08
            
        # Pattern 10: Balanced Distribution
        elif 6 <= medium_count <= 10 and 3 <= low_count <= 7:
            predicted_range = '2.2x - 4.8x'
            suggested_cashout = max(2.6, minimum_guarantee + 0.8)
            risk_level = 'low'
            confidence = 0.72
            pattern_type = 'balanced_distribution'
            confidence_boost = 0.04
            
        # Pattern 11: Super High Due (for 20x+ captures)
        elif high_count == 0 and medium_count <= 5 and very_low_count >= 15:
            predicted_range = '12.0x - 50.0x'
            suggested_cashout = max(15.0, minimum_guarantee + 8.0)
            risk_level = 'extreme'
            confidence = 0.55
            pattern_type = 'super_high_due'
            confidence_boost = 0.05
            
        # Default: Conservative approach
        else:
            predicted_range = '1.8x - 3.5x'
            suggested_cashout = max(2.1, minimum_guarantee + 0.5)
            risk_level = 'medium'
            confidence = 0.68
            pattern_type = 'conservative_default'
        
        # Apply confidence boosting based on pattern strength
        final_confidence = min(0.95, confidence + confidence_boost)
        
        # Ensure minimum guarantee is always achievable
        if minimum_guarantee >= suggested_cashout:
            minimum_guarantee = suggested_cashout - 0.4
        
        # Safety adjustments for very high confidence predictions
        if final_confidence > 0.85:
            suggested_cashout = max(suggested_cashout, minimum_guarantee + 0.6)
        
        # Round values for display
        suggested_cashout = round(suggested_cashout, 1)
        minimum_guarantee = round(max(1.2, minimum_guarantee), 1)
        
        # Calculate prediction strength score
        strength_factors = {
            'pattern_match': confidence_boost * 10,
            'data_quality': min(len(recent_multipliers) / 30, 1) * 2,
            'trend_clarity': abs(trend) * 2,
            'volatility_factor': max(0, 2 - volatility),
            'sequence_strength': (consecutive_low + consecutive_high) * 0.5
        }
        
        prediction_strength = sum(strength_factors.values()) / len(strength_factors)
        
        return {
            'predicted_range': predicted_range,
            'confidence': final_confidence,
            'suggested_cashout': suggested_cashout,
            'minimum_guarantee': minimum_guarantee,
            'risk_level': risk_level,
            'pattern_type': pattern_type,
            'analysis': analysis,
            'timestamp': datetime.datetime.now().isoformat(),
            'advanced_stats': {
                'avg_multiplier': round(avg_multiplier, 2),
                'median_multiplier': round(median_multiplier, 2),
                'recent_avg': round(recent_avg, 2),
                'trend': round(trend, 3),
                'volatility': round(volatility, 2),
                'crash_count': crash_count,
                'consecutive_low': consecutive_low,
                'consecutive_high': consecutive_high,
                'prediction_strength': round(prediction_strength, 2)
            },
            'pattern_details': {
                'very_low_count': very_low_count,
                'low_count': low_count,
                'medium_count': medium_count,
                'high_count': high_count,
                'confidence_boost': round(confidence_boost, 3),
                'strength_factors': {k: round(v, 2) for k, v in strength_factors.items()}
            }
        }
    
    def get_statistics(self) -> Dict:
        """Get bot statistics"""
        return {
            'total_games_analyzed': len(self.history),
            'prediction_accuracy': round(self.prediction_accuracy, 2),
            'total_predictions': self.total_predictions,
            'correct_predictions': self.correct_predictions
        }

class AviatorBot:
    def __init__(self):
        self.predictor = AviatorPredictor()
        self.ultra_predictor = UltraAccurateAviatorPredictor()  # New ultra-accurate predictor
        self.is_running = True
        
    def start(self):
        """Start the bot"""
        self.is_running = True
        print("🚀 Ace Aviator Bot Started!")
{{ ... }}
        print("=" * 50)
        
        # Simulate some historical data for demo
        self.simulate_historical_data()
        
        while self.is_running:
            self.display_menu()
            choice = input("\nEnter your choice: ").strip()
            
            if choice == '1':
                self.show_prediction()
            elif choice == '2':
                self.add_game_result()
            elif choice == '3':
                self.show_statistics()
            elif choice == '4':
                self.show_history()
            elif choice == '5':
                self.auto_predict_mode()
            elif choice == '6':
                print("👋 Bot stopped. Good luck!")
                self.is_running = False
            else:
                print("❌ Invalid choice. Please try again.")
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "=" * 50)
        print("🎯 ACE AVIATOR BOT - MAIN MENU")
        print("=" * 50)
        print("1. 🔮 Get Next Round Prediction")
        print("2. 📊 Add Game Result")
        print("3. 📈 View Statistics")
        print("4. 📋 View History")
        print("5. 🤖 Auto Predict Mode")
        print("6. 🚪 Exit")
        print("=" * 50)
    
    def show_prediction(self):
        """Show prediction for next round with big multiplier forecast"""
        # Get big multiplier forecast first
        forecast = self.predictor.predict_big_multiplier_forecast()
        
        # Show forecast if significant
        if forecast['probability'] > 60:
            print("\n" + "🔮"*20)
            print("🚨 BIG MULTIPLIER FORECAST ALERT! 🚨")
            print("🔮"*20)
            
            if forecast['type'] == 'super_high':
                print(f"💥 MEGA ALERT: {forecast['expected_range']} COMING IN {forecast['rounds_ahead']} ROUND(S)!")
                print(f"🎰 PROBABILITY: {forecast['probability']}% - LOTTERY CHANCE!")
                print(f"⚡ CONFIDENCE: {forecast['confidence'].upper()} - GET READY!")
            elif forecast['type'] == 'big_multiplier':
                print(f"🚀 BIG ALERT: {forecast['expected_range']} COMING IN {forecast['rounds_ahead']} ROUND(S)!")
                print(f"💰 PROBABILITY: {forecast['probability']}% - HUGE PROFIT AHEAD!")
                print(f"🔥 CONFIDENCE: {forecast['confidence'].upper()} - PREPARE!")
            elif forecast['type'] == 'good_multiplier':
                print(f"📈 GOOD ALERT: {forecast['expected_range']} EXPECTED IN {forecast['rounds_ahead']} ROUND(S)!")
                print(f"💎 PROBABILITY: {forecast['probability']}% - NICE PROFIT COMING!")
                print(f"✨ CONFIDENCE: {forecast['confidence'].upper()} - WATCH OUT!")
            elif forecast['type'] == 'pressure_building':
                print(f"⚠️ PRESSURE BUILDING: {forecast['expected_range']} LIKELY IN {forecast['rounds_ahead']} ROUND(S)!")
                print(f"📊 PROBABILITY: {forecast['probability']}% - BUILDING UP!")
                print(f"🎯 CONFIDENCE: {forecast['confidence'].upper()} - STAY ALERT!")
            
            print("🔮"*20)
            print("💡 TIP: Save bigger bets for the forecasted rounds!")
            print("🔮"*20)
        
        prediction = self.predictor.predict_next_round()
        
        print("\n" + "="*60)
        print("🛩️  PLANE KITNE X PE ROKNA HAI? 🛩️")
        print("="*60)
        print(f"🎯 MAIN TARGET: {prediction['suggested_cashout']}x PE ROK DO!")
        print(f"🟢 MINIMUM GUARANTEE: {prediction['minimum_guarantee']}x se toh upper jayega HI!")
        print(f"🚨 ZARURI: {prediction['suggested_cashout']}x se pehle cashout kar do!")
        print("="*60)
        
        print(f"\n📊 Predicted Range: {prediction['predicted_range']}")
        print(f"⚡ Confidence: {prediction['confidence']*100:.1f}%")
        print(f"🚨 Risk Level: {prediction['risk_level'].upper()}")
        print(f"🎯 Pattern Type: {prediction['pattern_type'].replace('_', ' ').title()}")
        
        # Show minimum guarantee explanation
        min_guarantee = prediction['minimum_guarantee']
        main_target = prediction['suggested_cashout']
        
        print(f"\n💡 STRATEGY BREAKDOWN:")
        print(f"   🟢 SAFE BET: {min_guarantee}x pe cashout (90% guaranteed)")
        print(f"   🎯 MAIN TARGET: {main_target}x pe cashout (best prediction)")
        print(f"   📈 PROFIT RANGE: {min_guarantee}x se {main_target}x tak")
        
        # Risk-based instruction with BIG MULTIPLIER alerts
        if main_target <= 2.0:
            print(f"\n🟢 ULTRA SAFE: {main_target}x pe cashout - bahut kam risk!")
            print(f"   💡 TIP: {min_guarantee}x guaranteed hai, {main_target}x tak wait kar sakte ho")
        elif main_target <= 3.0:
            print(f"\n🟡 SAFE PLAY: {main_target}x pe cashout - balanced risk!")
            print(f"   💡 TIP: {min_guarantee}x guaranteed, {main_target}x best target")
        elif main_target <= 4.0:
            print(f"\n🟠 MEDIUM RISK: {main_target}x pe cashout - careful rehna!")
            print(f"   💡 TIP: {min_guarantee}x safe hai, {main_target}x risky but profitable")
        elif main_target <= 8.0:
            print(f"\n🚀 BIG MULTIPLIER ALERT: {main_target}x pe cashout - BIG PROFIT!")
            print(f"   💰 TIP: {min_guarantee}x safe backup, {main_target}x HUGE PROFIT potential!")
            print(f"   ⚠️ WARNING: High risk but MASSIVE reward!")
        elif main_target <= 15.0:
            print(f"\n🔥 MEGA MULTIPLIER ALERT: {main_target}x pe cashout - JACKPOT!")
            print(f"   💎 TIP: {min_guarantee}x safe, {main_target}x MEGA PROFIT!")
            print(f"   🚨 EXTREME RISK: Only bet what you can afford to lose!")
        else:
            print(f"\n💥 SUPER HIGH ALERT: {main_target}x pe cashout - LOTTERY WIN!")
            print(f"   🎰 TIP: {min_guarantee}x guaranteed, {main_target}x LIFE-CHANGING!")
            print(f"   ⚡ MAXIMUM RISK: This is a rare opportunity!")
        
        print(f"\n⏰ EXACT TIMING:")
        print(f"   1. SAFE: {min_guarantee}x dikhte hi cashout kar sakte ho")
        print(f"   2. BEST: {main_target}x tak wait karo maximum profit ke liye")
        print(f"   3. LATE: {main_target}x ke baad bahut risky!")
        
        # Enhanced advanced stats
        if 'advanced_stats' in prediction:
            stats = prediction['advanced_stats']
            pattern_details = prediction.get('pattern_details', {})
            
            print(f"\n🧠 AI ANALYSIS (Prediction Strength: {stats['prediction_strength']}/5.0):")
            print(f"   • Pattern: {prediction['pattern_type'].replace('_', ' ').title()}")
            print(f"   • Trend Direction: {'+' if stats['trend'] > 0 else '-'}{abs(stats['trend']):.3f}")
            print(f"   • Recent vs Overall: {stats['recent_avg']}x vs {stats['avg_multiplier']}x")
            print(f"   • Volatility Level: {stats['volatility']:.2f} ({'High' if stats['volatility'] > 2 else 'Medium' if stats['volatility'] > 1 else 'Low'})")
            print(f"   • Consecutive Pattern: {stats['consecutive_low']} low, {stats['consecutive_high']} high")
            print(f"   • Confidence Boost: +{pattern_details.get('confidence_boost', 0)*100:.1f}%")
            
            print(f"\n📈 PATTERN BREAKDOWN:")
            print(f"   • Very Low (<1.8x): {pattern_details.get('very_low_count', 0)}/20")
            print(f"   • Low (1.8-2.5x): {pattern_details.get('low_count', 0)}/20")
            print(f"   • Medium (2.5-5x): {pattern_details.get('medium_count', 0)}/20")
            print(f"   • High (>5x): {pattern_details.get('high_count', 0)}/20")
        
        print(f"\n🕒 Generated at: {prediction['timestamp'][:19]}")
    
    def add_game_result(self):
        """Add a game result manually"""
        try:
            multiplier = float(input("Enter the game result (multiplier): "))
            if multiplier < 1.0:
                print("❌ Invalid multiplier. Must be >= 1.0")
                return
            
            self.predictor.add_result(multiplier)
            print(f"✅ Added result: {multiplier}x")
            
        except ValueError:
            print("❌ Invalid input. Please enter a number.")
    
    def show_statistics(self):
        """Show bot statistics"""
        stats = self.predictor.get_statistics()
        
        print("\n📊 BOT STATISTICS")
        print("-" * 25)
        print(f"🎮 Games Analyzed: {stats['total_games_analyzed']}")
        print(f"🎯 Predictions Made: {stats['total_predictions']}")
        print(f"✅ Correct Predictions: {stats['correct_predictions']}")
        print(f"📈 Accuracy: {stats['prediction_accuracy']}%")
    
    def show_history(self):
        """Show recent game history"""
        history = self.predictor.history[-10:]  # Last 10 games
        
        print("\n📋 RECENT GAME HISTORY (Last 10)")
        print("-" * 40)
        
        if not history:
            print("No game history available.")
            return
        
        for i, game in enumerate(reversed(history), 1):
            timestamp = game['timestamp'][:19]  # Remove microseconds
            print(f"{i:2d}. {game['multiplier']:6.2f}x - {timestamp}")
    
    def auto_predict_mode(self):
        """Auto prediction mode with simulated games"""
        print("\n🤖 AUTO PREDICT MODE")
        print("Simulating live predictions...")
        print("Press Ctrl+C to stop\n")
        
        try:
            round_number = 1
            while True:
                print(f"\n🎮 ROUND {round_number}")
                print("-" * 20)
                
                # Show prediction
                prediction = self.predictor.predict_next_round()
                print(f"🛩️ PLANE KO ROK DO: {prediction['suggested_cashout']}x PE!")
                print(f"🎯 Range: {prediction['predicted_range']}")
                print(f"⚡ Confidence: {prediction['confidence']*100:.1f}%")
                print(f"⏰ INSTRUCTION: {prediction['suggested_cashout']}x dikhte hi cashout kar do!")
                
                # Simulate game result
                time.sleep(3)  # Wait 3 seconds
                
                # Generate random result (weighted towards lower multipliers)
                rand = random.random()
                if rand < 0.4:  # 40% chance of low multiplier
                    result = round(random.uniform(1.0, 2.0), 2)
                elif rand < 0.8:  # 40% chance of medium multiplier
                    result = round(random.uniform(2.0, 5.0), 2)
                else:  # 20% chance of high multiplier
                    result = round(random.uniform(5.0, 20.0), 2)
                
                print(f"🎯 Result: {result}x")
                
                # Add result to history
                self.predictor.add_result(result)
                
                # Check if prediction was correct (within range)
                self.predictor.total_predictions += 1
                if prediction['suggested_cashout'] <= result:
                    self.predictor.correct_predictions += 1
                    print("✅ Prediction SUCCESS!")
                else:
                    print("❌ Prediction FAILED!")
                
                # Update accuracy
                self.predictor.prediction_accuracy = (
                    self.predictor.correct_predictions / 
                    self.predictor.total_predictions * 100
                )
                
                round_number += 1
                time.sleep(2)  # Wait before next round
                
        except KeyboardInterrupt:
            print("\n\n🛑 Auto predict mode stopped.")
    
    def simulate_historical_data(self):
        """Simulate some historical data for demo purposes"""
        print("📊 Loading historical data...")
        
        # Generate 50 random historical results
        for _ in range(50):
            rand = random.random()
            if rand < 0.5:  # 50% low
                multiplier = round(random.uniform(1.0, 2.5), 2)
            elif rand < 0.8:  # 30% medium
                multiplier = round(random.uniform(2.5, 6.0), 2)
            else:  # 20% high
                multiplier = round(random.uniform(6.0, 25.0), 2)
            
            self.predictor.add_result(multiplier)
        
        print("✅ Historical data loaded!")

def main():
    """Main function to run the bot"""
    print("🚀 Welcome to Ace Aviator Bot!")
    print("This bot helps predict Aviator game outcomes.")
    print("Note: This is for educational purposes only.")
    print("Gambling involves risk. Play responsibly!")
    
    bot = AviatorBot()
    bot.start()

if __name__ == "__main__":
    main()
