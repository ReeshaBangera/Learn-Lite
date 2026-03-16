import requests
import time

BASE_URL = "http://localhost:8000"

def test_chat_endpoint():
    """Test the chat endpoint with various prompts"""
    print("=== Testing Chat Endpoint ===")

    test_prompts = [
        "What is the capital of France?",
        "Explain quantum computing in simple terms",
        "Write a short poem about technology",
        "What are the benefits of renewable energy?"
    ]

    for i, prompt in enumerate(test_prompts, 1):
        print(f"\nTest {i}: {prompt}")
        try:
            start_time = time.time()
            response = requests.post(f"{BASE_URL}/chat", data={'question': prompt})
            end_time = time.time()

            print(f"Status Code: {response.status_code}")
            print(f"Response Time: {end_time - start_time:.2f}s")

            if response.status_code == 200:
                result = response.json()
                answer = result.get('answer', '')
                print(f"Answer Length: {len(answer)} characters")
                print(f"Answer Preview: {answer[:150]}...")
                print("✅ PASS")
            else:
                print(f"❌ FAIL - Error: {response.text}")

        except Exception as e:
            print(f"❌ ERROR - {e}")

def test_analyze_endpoint():
    """Test the document analysis endpoint"""
    print("\n=== Testing Document Analysis Endpoint ===")

    test_content = """
    Artificial Intelligence (AI) is transforming industries worldwide. Machine learning algorithms can analyze vast amounts of data to identify patterns and make predictions. Deep learning, a subset of machine learning, uses neural networks to process complex information.

    Key applications of AI include:
    1. Natural Language Processing for chatbots and translation
    2. Computer Vision for image recognition and autonomous vehicles
    3. Predictive Analytics for business intelligence
    4. Robotics for automation in manufacturing

    The future of AI holds great promise but also raises important ethical considerations about privacy, bias, and job displacement.
    """

    try:
        start_time = time.time()
        response = requests.post(f"{BASE_URL}/analyze", data={'content': test_content})
        end_time = time.time()

        print(f"Status Code: {response.status_code}")
        print(f"Response Time: {end_time - start_time:.2f}s")

        if response.status_code == 200:
            result = response.json()
            summary = result.get('summary', '')
            content = result.get('content', '')

            print(f"Summary Length: {len(summary)} characters")
            print(f"Content Length: {len(content)} characters")
            print(f"Summary Preview: {summary[:200]}...")
            print("✅ PASS")
        else:
            print(f"❌ FAIL - Error: {response.text}")

    except Exception as e:
        print(f"❌ ERROR - {e}")

def test_image_generation():
    """Test the image generation endpoint"""
    print("\n=== Testing Image Generation Endpoint ===")

    test_prompt = "A beautiful sunset over mountains with vibrant colors"

    try:
        start_time = time.time()
        response = requests.post(f"{BASE_URL}/generate-image", data={'prompt': test_prompt})
        end_time = time.time()

        print(f"Status Code: {response.status_code}")
        print(f"Response Time: {end_time - start_time:.2f}s")

        if response.status_code == 200:
            result = response.json()
            print(f"Response: {result}")
            print("✅ PASS")
        else:
            print(f"❌ FAIL - Error: {response.text}")

    except Exception as e:
        print(f"❌ ERROR - {e}")

def test_error_handling():
    """Test error handling scenarios"""
    print("\n=== Testing Error Handling ===")

    # Test empty question
    try:
        response = requests.post(f"{BASE_URL}/chat", data={'question': ''})
        print(f"Empty Question - Status: {response.status_code}")
        if response.status_code == 400:
            print("✅ PASS - Correctly rejected empty question")
        else:
            print("❌ FAIL - Should return 400 for empty question")
    except Exception as e:
        print(f"❌ ERROR - {e}")

    # Test invalid analyze request
    try:
        response = requests.post(f"{BASE_URL}/analyze", data={})
        print(f"Empty Analyze - Status: {response.status_code}")
        if response.status_code == 400:
            print("✅ PASS - Correctly rejected empty analyze request")
        else:
            print("❌ FAIL - Should return 400 for empty analyze request")
    except Exception as e:
        print(f"❌ ERROR - {e}")

if __name__ == "__main__":
    print("🚀 Starting API Testing Suite")
    print("=" * 50)

    test_chat_endpoint()
    test_analyze_endpoint()
    test_image_generation()
    test_error_handling()

    print("\n" + "=" * 50)
    print("🏁 API Testing Complete")
