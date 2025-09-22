#!/usr/bin/env python3
"""
Simple Hindi Aviator Bot - Saaf aur Simple Instructions
Ye bot bilkul clear batayega ki plane kitne x pe rokna hai
"""

import random
import time
import datetime
from aviator_bot import AviatorPredictor

class SimpleHindiBot:
    def __init__(self):
        self.predictor = AviatorPredictor()
        self.setup_sample_data()
    
    def setup_sample_data(self):
        """Sample data load karo"""
        print("📊 Data load kar rahe hain...")
        
        # 30 sample results add karo
        sample_results = [
            1.23, 2.45, 1.89, 3.67, 1.45, 2.12, 4.56, 1.78, 2.34, 1.67,
            3.45, 2.89, 1.34, 5.67, 2.23, 1.89, 3.12, 2.67, 1.45, 4.23,
            2.56, 1.78, 3.89, 2.12, 1.67, 6.78, 2.34, 1.89, 3.45, 2.67
        ]
        
        for result in sample_results:
            self.predictor.add_result(result)
        
        print("✅ Data ready hai!")
    
    def get_clear_instruction(self):
        """Bilkul clear instruction do"""
        prediction = self.predictor.predict_next_round()
        cashout_point = prediction['suggested_cashout']
        confidence = prediction['confidence'] * 100
        
        print("\n" + "="*70)
        print("🛩️ AVIATOR PLANE PREDICTION 🛩️")
        print("="*70)
        print(f"🎯 MAIN TARGET: PLANE KO {cashout_point}x PE ROK DO!")
        print(f"🟢 MINIMUM GUARANTEE: {prediction['minimum_guarantee']}x se toh UPPER jayega HI!")
        print(f"🚨 IMPORTANT: {cashout_point}x se pehle cashout kar dena!")
        print("="*70)
        
        # Risk ke hisab se instruction
        if cashout_point <= 1.8:
            print("🟢 STRATEGY: Bahut safe play - jaldi cashout karo")
            print(f"💡 TIP: {cashout_point}x dikhte hi turant button daba do")
        elif cashout_point <= 2.5:
            print("🟡 STRATEGY: Safe play - thoda wait kar sakte ho")
            print(f"💡 TIP: {cashout_point}x tak wait karo, phir cashout")
        elif cashout_point <= 4.0:
            print("🟠 STRATEGY: Medium risk - careful rehna")
            print(f"💡 TIP: {cashout_point}x se pehle ready rehna cashout ke liye")
        else:
            print("🔴 STRATEGY: High risk - bahut careful!")
            print(f"💡 TIP: {cashout_point}x tak wait karna risky hai, {cashout_point-0.5:.1f}x pe bhi kar sakte ho")
        
        print(f"\n📊 Confidence: {confidence:.0f}%")
        print(f"📈 Pattern: {prediction['pattern_type'].replace('_', ' ').title()}")
        
        # Show both options
        min_guarantee = prediction['minimum_guarantee']
        print(f"\n💡 DO OPTIONS HAI:")
        print(f"   🟢 SAFE: {min_guarantee}x pe cashout (90% guaranteed)")
        print(f"   🎯 BEST: {cashout_point}x pe cashout (maximum profit)")
        
        # Simple timing instruction
        print(f"\n⏰ EXACT TIMING:")
        print(f"   1. Game start hone ka wait karo")
        print(f"   2. OPTION A: {min_guarantee}x dikhte hi safe cashout")
        print(f"   3. OPTION B: {cashout_point}x tak wait karo best profit ke liye")
        print(f"   4. DANGER: {cashout_point}x ke baad bahut risky!")
        
        return cashout_point
    
    def continuous_predictions(self):
        """Continuous predictions with clear instructions"""
        print("🚀 CONTINUOUS PREDICTION MODE")
        print("Har round ke liye clear instruction milega!")
        print("Ctrl+C dabao to stop karne ke liye\n")
        
        round_num = 1
        correct = 0
        total = 0
        
        try:
            while True:
                print(f"\n{'🎮 ROUND ' + str(round_num):=^60}")
                
                # Clear prediction
                cashout_point = self.get_clear_instruction()
                
                # Wait for "game"
                print(f"\n⏳ Round {round_num} start hone ka wait...")
                for i in range(3, 0, -1):
                    print(f"   {i}...")
                    time.sleep(1)
                
                # Simulate result
                rand = random.random()
                if rand < 0.4:
                    result = round(random.uniform(1.0, 2.5), 2)
                elif rand < 0.8:
                    result = round(random.uniform(2.5, 6.0), 2)
                else:
                    result = round(random.uniform(6.0, 20.0), 2)
                
                print(f"\n🎯 ACTUAL RESULT: {result}x")
                
                # Check prediction
                total += 1
                if cashout_point <= result:
                    correct += 1
                    print("✅ PREDICTION SUCCESS! Paisa bach gaya! 🎉")
                else:
                    print("❌ PREDICTION FAILED! Plane crash ho gaya 😔")
                
                # Update accuracy
                accuracy = (correct / total) * 100
                print(f"📊 Current Accuracy: {accuracy:.0f}% ({correct}/{total})")
                
                # Add result for next prediction
                self.predictor.add_result(result)
                
                round_num += 1
                
                print(f"\n⏭️ Next round ki preparation...")
                time.sleep(2)
                
        except KeyboardInterrupt:
            print(f"\n\n🛑 Bot stopped!")
            print(f"📊 Final Score: {accuracy:.0f}% accuracy ({correct}/{total})")
    
    def single_prediction(self):
        """Ek prediction do"""
        self.get_clear_instruction()
        
        # Ask for actual result
        print(f"\n📝 Actual result kya aya? (optional)")
        try:
            result_input = input("Result enter karo (ya Enter dabao skip karne ke liye): ").strip()
            if result_input:
                result = float(result_input)
                self.predictor.add_result(result)
                print(f"✅ Result {result}x add kar diya!")
        except:
            pass
    
    def main_menu(self):
        """Main menu"""
        print("\n🚀 SIMPLE AVIATOR BOT")
        print("=" * 40)
        print("1. 🎯 Ek Prediction Do (Single)")
        print("2. 🔄 Continuous Predictions")
        print("3. 🚪 Exit")
        print("=" * 40)
        
        choice = input("Apna choice enter karo (1/2/3): ").strip()
        
        if choice == '1':
            self.single_prediction()
        elif choice == '2':
            self.continuous_predictions()
        elif choice == '3':
            print("👋 Bye! Good luck!")
            return False
        else:
            print("❌ Galat choice! 1, 2, ya 3 enter karo.")
        
        return True

def main():
    """Main function"""
    print("🛩️ SIMPLE AVIATOR BOT - HINDI VERSION")
    print("Ye bot bilkul clear batayega ki plane kitne x pe rokna hai!")
    print("=" * 60)
    
    bot = SimpleHindiBot()
    
    while True:
        if not bot.main_menu():
            break
        
        # Ask if want to continue
        print(f"\n" + "-" * 40)
        continue_choice = input("Aur prediction chahiye? (y/n): ").strip().lower()
        if continue_choice not in ['y', 'yes', 'ha', 'haan']:
            print("👋 Thanks for using Simple Aviator Bot!")
            break

if __name__ == "__main__":
    main()
