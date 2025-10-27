"""
Test script to verify Health LLM Diana setup and functionality

Run this after starting the server to test all endpoints.
"""

import requests
import json
import time
from typing import Dict, Any


class HealthLLMTester:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.tests_passed = 0
        self.tests_failed = 0
    
    def test_health_check(self):
        """Test server health endpoint"""
        print("\n" + "="*60)
        print("TEST 1: Health Check")
        print("="*60)
        
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Server is healthy")
                print(f"   Status: {data.get('status')}")
                print(f"   Model Status: {data.get('model_status')}")
                self.tests_passed += 1
            else:
                print(f"❌ Health check failed: {response.status_code}")
                self.tests_failed += 1
        
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to server. Is it running?")
            print("   Run: python main.py")
            self.tests_failed += 1
        except Exception as e:
            print(f"❌ Error: {e}")
            self.tests_failed += 1
    
    def test_ask_endpoint(self):
        """Test general health question endpoint"""
        print("\n" + "="*60)
        print("TEST 2: Ask Health Question")
        print("="*60)
        
        try:
            payload = {
                "query": "What are the top 3 factors that influence longevity?",
                "user_context": {
                    "age": 45,
                    "interest": "preventive health"
                }
            }
            
            print(f"Query: {payload['query']}")
            print("Sending request... (this may take 10-15 seconds)")
            
            start_time = time.time()
            response = requests.post(
                f"{self.base_url}/api/ask",
                json=payload,
                timeout=60
            )
            elapsed_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Response received in {elapsed_time:.1f}s")
                print(f"\nModel: {data.get('model', 'unknown')}")
                print(f"\nResponse preview:")
                response_text = data.get('response', '')
                print(response_text[:300] + "..." if len(response_text) > 300 else response_text)
                self.tests_passed += 1
            else:
                print(f"❌ Request failed: {response.status_code}")
                print(f"   Error: {response.text}")
                self.tests_failed += 1
        
        except Exception as e:
            print(f"❌ Error: {e}")
            self.tests_failed += 1
    
    def test_analyze_profile(self):
        """Test health profile analysis endpoint"""
        print("\n" + "="*60)
        print("TEST 3: Analyze Health Profile")
        print("="*60)
        
        try:
            payload = {
                "age": 45,
                "gender": "male",
                "weight": 80,
                "height": 175,
                "activity_level": "moderate",
                "sleep_hours": 7,
                "stress_level": "moderate"
            }
            
            print(f"Profile: {payload['age']}y, {payload['weight']}kg, {payload['height']}cm")
            print("Analyzing... (this may take 15-20 seconds)")
            
            start_time = time.time()
            response = requests.post(
                f"{self.base_url}/api/analyze-profile",
                json=payload,
                timeout=60
            )
            elapsed_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Analysis completed in {elapsed_time:.1f}s")
                
                analysis = data.get('analysis', {})
                print(f"\nBMI: {analysis.get('bmi', 'N/A')}")
                print(f"BMI Category: {analysis.get('bmi_category', 'N/A')}")
                
                recommendations = analysis.get('recommendations', [])
                if recommendations:
                    print(f"\nTop Recommendations ({len(recommendations)}):")
                    for i, rec in enumerate(recommendations[:3], 1):
                        print(f"  {i}. {rec[:80]}...")
                
                self.tests_passed += 1
            else:
                print(f"❌ Request failed: {response.status_code}")
                print(f"   Error: {response.text}")
                self.tests_failed += 1
        
        except Exception as e:
            print(f"❌ Error: {e}")
            self.tests_failed += 1
    
    def test_longevity_prediction(self):
        """Test longevity prediction endpoint"""
        print("\n" + "="*60)
        print("TEST 4: Longevity Prediction")
        print("="*60)
        
        try:
            payload = {
                "age": 50,
                "gender": "female",
                "weight": 65,
                "height": 165,
                "activity_level": "very active",
                "sleep_hours": 8,
                "stress_level": "low"
            }
            
            print(f"Profile: {payload['age']}y, {payload['activity_level']}, {payload['sleep_hours']}h sleep")
            print("Predicting... (this may take 15-20 seconds)")
            
            start_time = time.time()
            response = requests.post(
                f"{self.base_url}/api/longevity-prediction",
                json=payload,
                timeout=60
            )
            elapsed_time = time.time() - start_time
            
            if response.status_code == 200:
                data = response.json()
                print(f"✅ Prediction completed in {elapsed_time:.1f}s")
                
                prediction = data.get('prediction', {})
                print(f"\nLongevity Score: {prediction.get('longevity_score', 'N/A')}/100")
                print(f"Interpretation: {prediction.get('score_interpretation', 'N/A')}")
                
                factors = prediction.get('factors', {})
                if factors:
                    print(f"\nFactor Analysis:")
                    for factor, status in factors.items():
                        emoji = "✅" if status == "positive" else "⚠️"
                        print(f"  {emoji} {factor.title()}: {status}")
                
                self.tests_passed += 1
            else:
                print(f"❌ Request failed: {response.status_code}")
                print(f"   Error: {response.text}")
                self.tests_failed += 1
        
        except Exception as e:
            print(f"❌ Error: {e}")
            self.tests_failed += 1
    
    def run_all_tests(self):
        """Run all tests"""
        print("\n" + "="*60)
        print("HEALTH LLM DIANA - TEST SUITE")
        print("="*60)
        print(f"Testing server at: {self.base_url}")
        print("\nNote: First request may take longer as model warms up")
        
        # Run tests
        self.test_health_check()
        
        if self.tests_failed == 0:  # Only continue if server is running
            self.test_ask_endpoint()
            self.test_analyze_profile()
            self.test_longevity_prediction()
        
        # Summary
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        print(f"✅ Tests Passed: {self.tests_passed}")
        print(f"❌ Tests Failed: {self.tests_failed}")
        print(f"Total Tests: {self.tests_passed + self.tests_failed}")
        
        if self.tests_failed == 0:
            print("\n🎉 All tests passed! Your setup is working correctly.")
            print("\nNext steps:")
            print("1. Open API docs: http://localhost:8000/docs")
            print("2. Try custom queries and profiles")
            print("3. Consider fine-tuning with your health data")
        else:
            print("\n⚠️ Some tests failed. Please check:")
            print("1. Is the server running? (python main.py)")
            print("2. Is the model downloaded?")
            print("3. Check server logs for errors")
        
        print("="*60 + "\n")


def main():
    """Main test execution"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Test Health LLM Diana")
    parser.add_argument("--url", type=str, default="http://localhost:8000",
                       help="Base URL of the server")
    
    args = parser.parse_args()
    
    tester = HealthLLMTester(args.url)
    tester.run_all_tests()


if __name__ == "__main__":
    main()
