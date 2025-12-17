import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_perplexity_api():
    """Test the Perplexity API with a simple request"""
    api_key = os.getenv("PERPLEXITY_API_KEY")
    
    if not api_key:
        return "❌ Perplexity API key not found in environment variables"
    
    url = "https://api.perplexity.ai/chat/completions"
    
    payload = {
        "model": "sonar",
        "messages": [
            {
                "role": "system",
                "content": "Be precise and concise."
            },
            {
                "role": "user",
                "content": "What are the current major trends in AI?"
            }
        ]
    }
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        response.raise_for_status()
        
        result = response.json()
        answer = result.get('choices', [{}])[0].get('message', {}).get('content', 'No content received')
        
        return f"✅ Perplexity API test successful!\nResponse: {answer[:100]}..."
        
    except requests.exceptions.RequestException as e:
        return f"❌ Perplexity API test failed: {str(e)}"
    except Exception as e:
        return f"❌ Perplexity API test failed: {str(e)}"

def test_copilot_api():
    """Test the Copilot API with a simple request"""
    # Note: Microsoft Copilot API integration would go here
    # For now, we're just verifying we have the key
    api_key = os.getenv("COPILOT_API_KEY")
    
    if not api_key:
        return "❌ Copilot API key not found in environment variables"
    
    # Since we don't have specific Copilot API endpoint details,
    # we're just confirming the key is present
    return f"✅ Copilot API key found: {api_key[:10]}..."

def main():
    print("🧪 Testing API Connections...\n")
    
    print("1. Testing Perplexity API:")
    perplexity_result = test_perplexity_api()
    print(perplexity_result)
    print()
    
    print("2. Testing Copilot API:")
    copilot_result = test_copilot_api()
    print(copilot_result)
    print()
    
    print("🏁 API Testing Complete")

if __name__ == "__main__":
    main()