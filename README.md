# AI Email Assistant with Flask and Ollama

A powerful AI-powered email assistant that helps you compose, reply, summarize, classify, improve emails, and extract action items using local AI models through Ollama.

## Features

- **✍️ Compose Email**: Generate professional emails from key points
- **💬 Reply to Email**: Create intelligent replies to incoming emails
- **📝 Summarize Email**: Get concise summaries of long emails
- **🏷️ Classify Email**: Automatically categorize and prioritize emails
- **✨ Improve Email**: Enhance grammar, clarity, and tone
- **✅ Extract Actions**: Identify action items and tasks from emails

## Prerequisites

1. **Python 3.8+**
2. **Ollama** - Install from [ollama.ai](https://ollama.ai)
3. **A language model** (e.g., llama2, mistral, etc.)

## Installation

### Step 1: Install Ollama

Download and install Ollama from [https://ollama.ai](https://ollama.ai)

### Step 2: Pull a Language Model

```bash
# Pull llama2 (recommended for general use)
ollama pull llama2

# Or try other models:
# ollama pull mistral
# ollama pull codellama
# ollama pull llama3
```

### Step 3: Verify Ollama is Running

```bash
# Check if Ollama is running
ollama list

# Start Ollama service if needed
ollama serve
```

### Step 4: Set Up the Email Assistant

```bash
# Clone or download the project
cd email-assistant

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Configuration

Edit `app.py` if you want to change the model or Ollama URL:

```python
# Change the model name
MODEL_NAME = "llama2"  # or "mistral", "codellama", etc.

# Change Ollama URL if running on different host/port
OLLAMA_URL = "http://localhost:11434/api/generate"
```

## Running the Application

```bash
# Make sure Ollama is running first
ollama serve

# In a new terminal, start the Flask app
python app.py
```

The application will start at `http://localhost:5000`

Open your browser and navigate to `http://localhost:5000`

## Usage

### Compose Email
1. Click on "Compose Email" card
2. Enter subject, recipient, and key points
3. Select the desired tone (professional, friendly, formal, casual)
4. Click "Generate Email"
5. The AI will compose a complete email for you

### Reply to Email
1. Click on "Reply to Email" card
2. Paste the original email
3. Enter points you want to address in the reply
4. Select tone
5. Click "Generate Reply"

### Summarize Email
1. Click on "Summarize Email" card
2. Paste the email content
3. Click "Summarize"
4. Get a concise 2-3 bullet point summary

### Classify Email
1. Click on "Classify Email" card
2. Paste the email content
3. Click "Classify"
4. Get priority level, category, and reasoning

### Improve Email
1. Click on "Improve Email" card
2. Paste your email draft
3. Click "Improve"
4. Get an improved version with better grammar and clarity

### Extract Action Items
1. Click on "Extract Actions" card
2. Paste the email content
3. Click "Extract Actions"
4. Get a list of all action items and tasks

## API Endpoints

The application provides REST API endpoints:

- `POST /api/compose` - Compose new email
- `POST /api/reply` - Generate email reply
- `POST /api/summarize` - Summarize email
- `POST /api/classify` - Classify email
- `POST /api/improve` - Improve email draft
- `POST /api/extract-actions` - Extract action items
- `POST /api/chat` - Generic chat endpoint

### Example API Usage

```python
import requests

# Compose email
response = requests.post('http://localhost:5000/api/compose', json={
    'subject': 'Meeting Request',
    'recipient': 'John Doe',
    'key_points': 'Schedule a meeting next week to discuss project updates',
    'tone': 'professional'
})

print(response.json()['email'])
```

## Project Structure

```
email-assistant/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── static/
│   └── app.js            # Frontend JavaScript
├── templates/
│   └── index.html        # Main UI template
└── README.md             # This file
```

## Customization

### Change AI Model

Edit `app.py` and change the `MODEL_NAME` variable:

```python
MODEL_NAME = "mistral"  # or any other model you've pulled
```

### Adjust AI Parameters

In the `generate_response` method of the `EmailAssistant` class:

```python
payload = {
    "model": self.model_name,
    "prompt": full_prompt,
    "stream": False,
    "temperature": 0.7,  # Adjust creativity (0.0 - 1.0)
    "top_p": 0.9,        # Add for nucleus sampling
    "max_tokens": 500    # Limit response length
}
```

### Add Custom Prompts

Extend the `EmailAssistant` class with new methods:

```python
def custom_feature(self, input_text):
    """Your custom feature"""
    prompt = f"""Your custom prompt with {input_text}"""
    return self.generate_response(prompt)
```

## Troubleshooting

### Ollama Connection Error
- Make sure Ollama is running: `ollama serve`
- Check if the model is installed: `ollama list`
- Verify the URL in `app.py` matches your Ollama configuration

### Slow Response Times
- Try a smaller model: `ollama pull llama2:7b`
- Reduce max_tokens in the generate_response method
- Use a GPU-enabled system if available

### Model Not Found
- Pull the model: `ollama pull llama2`
- Check model name matches exactly in `app.py`

## Advanced Features

### Using Different Models for Different Tasks

You can customize which model to use for each feature:

```python
# In app.py, modify the EmailAssistant class
def __init__(self):
    self.compose_model = "llama2"
    self.summary_model = "mistral"  # Faster for summaries
```

### Adding Database Support

To store email history, add SQLAlchemy:

```bash
pip install flask-sqlalchemy
```

### Adding Authentication

Implement user authentication with Flask-Login:

```bash
pip install flask-login
```

## Contributing

Feel free to fork this project and add your own features!

## License

MIT License - Feel free to use this project for personal or commercial purposes.

## Credits

- Built with Flask and Python
- Powered by Ollama
- UI inspired by modern web design principles

## Support

For issues or questions:
1. Check Ollama documentation: https://ollama.ai/docs
2. Check Flask documentation: https://flask.palletsprojects.com/
3. Review the troubleshooting section above

## Future Enhancements

- [ ] Email template management
- [ ] Multi-language support
- [ ] Email scheduling
- [ ] Integration with email providers (Gmail, Outlook)
- [ ] Batch processing
- [ ] Email analytics
- [ ] Custom AI training on your writing style
- [ ] Mobile responsive design improvements
- [ ] Dark mode

---

**Note**: This is a local-only application. All processing happens on your machine. No data is sent to external servers.