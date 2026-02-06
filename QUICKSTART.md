# Quick Start Guide - AI Email Assistant

## Prerequisites Check

Before starting, make sure you have:
- ✅ Python 3.8 or higher installed
- ✅ Ollama installed ([Download here](https://ollama.ai))

## 5-Minute Setup

### 1. Install Ollama
```bash
# Download from https://ollama.ai and install
# Then verify installation:
ollama --version
```

### 2. Download a Language Model
```bash
# This downloads the llama2 model (~3.8GB)
ollama pull llama2

# Verify the model is installed
ollama list
```

### 3. Start Ollama Server
```bash
# Keep this terminal open
ollama serve
```

### 4. Set Up Email Assistant (New Terminal)
```bash
# Navigate to project directory
cd email-assistant

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 5. Run the Application
```bash
# Make sure Ollama is still running in the other terminal
python app.py
```

### 6. Open Your Browser
```
http://localhost:5000
```

## Testing the Setup

Run the test script to verify everything works:
```bash
python test_setup.py
```

## First Task - Try Composing an Email

1. Click "Compose Email" on the dashboard
2. Fill in:
   - Subject: "Meeting Request"
   - Recipient: "John Doe"
   - Key Points: "Need to discuss Q4 project timeline and budget"
   - Tone: "Professional"
3. Click "Generate Email"
4. Wait for AI to compose your email (takes 10-30 seconds)

## Common Issues

### "Cannot connect to Ollama"
**Solution**: Make sure Ollama is running
```bash
ollama serve
```

### "Model not found"
**Solution**: Pull the model first
```bash
ollama pull llama2
```

### "Port 5000 already in use"
**Solution**: Change the port in `app.py`
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Slow responses
**Solution**: 
- Use a smaller model: `ollama pull llama2:7b`
- Close other heavy applications
- First request is always slower (model loading)

## Next Steps

- Try all 6 features (Compose, Reply, Summarize, Classify, Improve, Extract)
- Check out `api_client_example.py` for programmatic usage
- Read the full `README.md` for advanced configuration

## Alternative Models to Try

```bash
# Faster but less capable
ollama pull mistral

# Code-focused
ollama pull codellama

# Latest (if available)
ollama pull llama3
```

Change the model in `app.py`:
```python
MODEL_NAME = "mistral"  # or your preferred model
```

## Getting Help

1. Check the `README.md` for detailed documentation
2. Run `python test_setup.py` to diagnose issues
3. Review Ollama docs: https://ollama.ai/docs
4. Check Flask docs: https://flask.palletsprojects.com/

---

**You're all set! Enjoy your AI Email Assistant! 🚀**