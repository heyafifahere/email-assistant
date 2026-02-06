#!/usr/bin/env python3
"""
Test script to verify Email Assistant setup
"""

import requests
import json

def test_ollama_connection():
    """Test if Ollama is running and accessible"""
    print("Testing Ollama connection...")
    try:
        response = requests.get('http://localhost:11434/api/tags', timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("✓ Ollama is running!")
            print(f"  Available models: {[m['name'] for m in models]}")
            return True
        else:
            print("✗ Ollama responded but with an error")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Cannot connect to Ollama. Make sure it's running (ollama serve)")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_ollama_generate():
    """Test if Ollama can generate text"""
    print("\nTesting Ollama text generation...")
    try:
        payload = {
            "model": "llama2",
            "prompt": "Say hello in one sentence.",
            "stream": False
        }
        response = requests.post('http://localhost:11434/api/generate', 
                               json=payload, 
                               timeout=30)
        
        if response.status_code == 200:
            result = response.json().get('response', '')
            print("✓ Text generation works!")
            print(f"  Test response: {result[:100]}...")
            return True
        else:
            print("✗ Generation failed")
            print(f"  Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_flask_app():
    """Test if Flask app is running"""
    print("\nTesting Flask application...")
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        if response.status_code == 200:
            print("✓ Flask app is running!")
            return True
        else:
            print("✗ Flask app responded but with an error")
            return False
    except requests.exceptions.ConnectionError:
        print("✗ Flask app is not running. Start it with: python app.py")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 50)
    print("Email Assistant - System Check")
    print("=" * 50)
    
    ollama_ok = test_ollama_connection()
    
    if ollama_ok:
        generate_ok = test_ollama_generate()
    else:
        print("\nSkipping generation test (Ollama not available)")
        generate_ok = False
    
    flask_ok = test_flask_app()
    
    print("\n" + "=" * 50)
    print("Summary:")
    print("=" * 50)
    print(f"Ollama Connection: {'✓ PASS' if ollama_ok else '✗ FAIL'}")
    print(f"Text Generation:   {'✓ PASS' if generate_ok else '✗ FAIL'}")
    print(f"Flask Application: {'✓ PASS' if flask_ok else '✗ FAIL'}")
    
    if ollama_ok and generate_ok and flask_ok:
        print("\n✓ All systems operational! You're ready to use Email Assistant.")
    elif ollama_ok and generate_ok:
        print("\n⚠ Ollama is working but Flask app needs to be started.")
        print("  Run: python app.py")
    elif not ollama_ok:
        print("\n⚠ Please start Ollama first:")
        print("  1. Open a terminal and run: ollama serve")
        print("  2. Make sure you have a model: ollama pull llama2")
    else:
        print("\n⚠ Some components need attention. Check the errors above.")
    
    print("=" * 50)


if __name__ == '__main__':
    main()