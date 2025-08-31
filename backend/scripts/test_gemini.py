#!/usr/bin/env python3
"""
Simple Gemini API Test Script
Author: Sudarson Roy Pratihar

Tests three key aspects:
1. Gemini API key is loaded properly from .env
2. Gemini API is responding
3. API response is parsed correctly without errors
"""

import os
import sys
import json
import requests
from pathlib import Path
from dotenv import load_dotenv


def test_env_loading():
    """Test 1: Check if Gemini key is loaded properly from .env"""
    print("🔍 Test 1: Checking .env file loading...")
    
    # Get the config/.env path
    script_dir = Path(__file__).parent
    backend_dir = script_dir.parent
    config_dir = backend_dir / "config"
    env_file = config_dir / ".env"
    
    print(f"   Looking for .env at: {env_file}")
    
    if not env_file.exists():
        print(f"   ❌ .env file not found at {env_file}")
        return False
    
    # Load the .env file
    load_dotenv(env_file)
    
    # Check if GEMINI_API_KEY is loaded
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("   ❌ GEMINI_API_KEY not found in environment variables")
        return False
    
    if not api_key.strip():
        print("   ❌ GEMINI_API_KEY is empty")
        return False
    
    # Mask the API key for display
    masked_key = api_key[:8] + "*" * (len(api_key) - 12) + api_key[-4:] if len(api_key) > 12 else "***"
    print(f"   ✅ GEMINI_API_KEY loaded successfully: {masked_key}")
    print(f"   ✅ Key length: {len(api_key)} characters")
    
    return True


def test_gemini_response():
    """Test 2: Check if Gemini API is responding"""
    print("\n🚀 Test 2: Testing Gemini API response...")
    
    # Get configuration
    api_key = os.getenv("GEMINI_API_KEY")
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-pro")
    base_url = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta")
    timeout = int(os.getenv("REQUEST_TIMEOUT", "30"))
    
    # Construct endpoint
    endpoint = f"{base_url}/models/{model_name}:generateContent"
    print(f"   Endpoint: {endpoint}")
    
    # Prepare request
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    }
    
    payload = {
        "contents": [{
            "role": "user",
            "parts": [{
                "text": "Say 'Hello from Gemini API test!' and nothing else."
            }]
        }],
        "generationConfig": {
            "maxOutputTokens": 200,
            "temperature": 0.1
        }
    }
    
    # Print input payload for debugging
    print("\n   📤 INPUT TO GEMINI:")
    print("   " + "="*40)
    print(f"   Headers: {json.dumps({k: v if k != 'x-goog-api-key' else f'{v[:8]}***{v[-4:]}' for k, v in headers.items()}, indent=6)}")
    print(f"   Payload: {json.dumps(payload, indent=6)}")
    print("   " + "="*40)
    
    try:
        print("   Sending request to Gemini API...")
        response = requests.post(endpoint, headers=headers, json=payload, timeout=timeout)
        
        print(f"   Status Code: {response.status_code}")
        
        # Print output response for debugging
        print("\n   📥 OUTPUT FROM GEMINI:")
        print("   " + "="*40)
        try:
            response_json = response.json()
            print(f"   Response JSON: {json.dumps(response_json, indent=6)}")
        except json.JSONDecodeError:
            print(f"   Raw Response Text: {response.text}")
        print("   " + "="*40)
        
        if response.status_code == 200:
            print("   ✅ Gemini API responded successfully")
            return True, response
        elif response.status_code == 401:
            print("   ❌ Authentication failed - check your API key")
            return False, None
        elif response.status_code == 403:
            print("   ❌ Access forbidden - check API key permissions")
            return False, None
        else:
            print(f"   ❌ API request failed with status {response.status_code}")
            print(f"   Response: {response.text[:200]}")
            return False, None
            
    except requests.exceptions.Timeout:
        print(f"   ❌ Request timed out after {timeout} seconds")
        return False, None
    except requests.exceptions.ConnectionError:
        print("   ❌ Connection error - check internet connection")
        return False, None
    except Exception as e:
        print(f"   ❌ Unexpected error: {str(e)}")
        return False, None


def test_response_parsing(response):
    """Test 3: Check if API response is parsed correctly without errors"""
    print("\n📝 Test 3: Testing API response parsing...")
    
    try:
        # Parse JSON response
        response_data = response.json()
        print("   ✅ JSON parsing successful")
        
        # Debug: Print the actual response structure
        print(f"   🔍 Response keys: {list(response_data.keys())}")
        
        # Check response structure
        if "candidates" not in response_data:
            print("   ❌ Response missing 'candidates' field")
            print(f"   🔍 Full response: {json.dumps(response_data, indent=2)}")
            return False
        
        if not response_data["candidates"]:
            print("   ❌ No candidates in response")
            return False
        
        candidate = response_data["candidates"][0]
        print(f"   🔍 Candidate keys: {list(candidate.keys())}")
        
        if "content" not in candidate:
            print("   ❌ Candidate missing 'content' field")
            print(f"   🔍 Candidate structure: {json.dumps(candidate, indent=2)}")
            return False
        
        content = candidate["content"]
        print(f"   🔍 Content keys: {list(content.keys())}")
        print(f"   🔍 Content structure: {json.dumps(content, indent=2)}")
        
        # Handle different possible response structures
        generated_text = None
        
        # Check if parts exist in content
        if "parts" in content and content["parts"]:
            if "text" in content["parts"][0]:
                generated_text = content["parts"][0]["text"]
                print(f"   ✅ Generated text extracted from parts: '{generated_text.strip()}'")
            else:
                print(f"   🔍 Parts structure: {json.dumps(content['parts'][0], indent=2)}")
        
        # Alternative: Check if text is directly in content
        elif "text" in content:
            generated_text = content["text"]
            print(f"   ✅ Generated text extracted from content: '{generated_text.strip()}'")
        
        # Alternative: Check for other possible text fields
        else:
            print(f"   ⚠️  Unexpected content structure. Searching for text...")
            # Try to find text anywhere in the structure
            def find_text_recursive(obj, path=""):
                if isinstance(obj, dict):
                    for key, value in obj.items():
                        if key == "text" and isinstance(value, str):
                            print(f"   🔍 Found text at {path}.{key}: '{value.strip()}'")
                            return value
                        elif isinstance(value, (dict, list)):
                            result = find_text_recursive(value, f"{path}.{key}")
                            if result:
                                return result
                elif isinstance(obj, list):
                    for i, item in enumerate(obj):
                        result = find_text_recursive(item, f"{path}[{i}]")
                        if result:
                            return result
                return None
            
            generated_text = find_text_recursive(candidate)
        
        if generated_text:
            print(f"   ✅ Successfully extracted generated text: '{generated_text.strip()}'")
        else:
            print("   ❌ Could not extract generated text from response")
            return False
        
        # Check for common response fields
        if "finishReason" in candidate:
            print(f"   ✅ Finish reason: {candidate['finishReason']}")
        
        # Check if safety ratings exist
        if "safetyRatings" in candidate:
            print(f"   ✅ Safety ratings present ({len(candidate['safetyRatings'])} ratings)")
        
        print("   ✅ Response structure is valid and parseable")
        return True
        
    except json.JSONDecodeError as e:
        print(f"   ❌ JSON parsing failed: {str(e)}")
        print(f"   Raw response: {response.text[:200]}")
        return False
    except KeyError as e:
        print(f"   ❌ Missing expected field in response: {str(e)}")
        try:
            print(f"   🔍 Response structure: {json.dumps(response_data, indent=2)[:500]}")
        except:
            print(f"   🔍 Raw response: {response.text[:500]}")
        return False
    except Exception as e:
        print(f"   ❌ Unexpected parsing error: {str(e)}")
        return False


def main():
    """Run all tests"""
    print("=" * 50)
    print("🧪 SIMPLE GEMINI API TEST")
    print("=" * 50)
    
    # Test 1: Environment loading
    if not test_env_loading():
        print("\n❌ Test 1 failed. Cannot proceed with API tests.")
        return False
    
    # Test 2: API response
    success, response = test_gemini_response()
    if not success:
        print("\n❌ Test 2 failed. Cannot test response parsing.")
        return False
    
    # Test 3: Response parsing
    if not test_response_parsing(response):
        print("\n❌ Test 3 failed. Response parsing has issues.")
        return False
    
    # Summary
    print("\n" + "=" * 50)
    print("🎉 ALL TESTS PASSED!")
    print("✅ 1. Gemini key loaded properly from .env")
    print("✅ 2. Gemini API is responding")
    print("✅ 3. API response parsing works correctly")
    print("=" * 50)
    
    return True


if __name__ == "__main__":
    print("Here we go!")
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️  Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Unexpected error: {str(e)}")
        sys.exit(1)