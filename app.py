from flask import Flask, render_template, request, jsonify, session
import requests
import json
from datetime import datetime
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'donottellothersthisismysecretkey'

# Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama2"

class EmailAssistant:
    """AI-powered email assistant using Ollama"""

    def __init__(self, model_name=MODEL_NAME):
        self.model_name = model_name
        self.ollama_url = OLLAMA_URL

    def generate_response(self, prompt, context=""):
        """Generate AI response using Ollama"""
        try:
            full_prompt = f"{context}\n\n{prompt}" if context else prompt

            payload = {
                "model": self.model_name,
                "prompt": full_prompt,
                "stream": False,
                "temperature": 0.7
            }

            response = requests.post(self.ollama_url, json=payload)

            if response.status_code == 200:
                return response.json()['response']
            else:
                return f"Error: Unable to generate response. Status code: {response.status_code}"
        except Exception as e:
            return f"Error connecting to Ollama: {str(e)}"
        
    def compose_email(self, subject, recipient, key_points, tone="professional"):
        """Compose an email based on key points"""
        prompt = f"""Write a {tone} email with the following details:
        Subject: {subject}
        Recipient: {recipient}
        Key points to include:
        {key_points}
        
        Please write a well-structured email."""

        return self.generate_response(prompt)

    def reply_to_email(self, original_email, reply_points, tone="professional"):
        """Generate a reply to an email"""
        prompt = f"""Write a {tone} reply to the following email:
        
        Original Email:
        {original_email}
        
        Points to address in the reply:
        {reply_points}
        
        Please write an appropriate reply."""

        return self.generate_response(prompt)

    def summarize_email(self, email_content):
        """Summarize an email"""
        prompt = f"""Summarize the following email in 2-3 bullet points:
        
        {email_content}
        
        Provide a consice summary."""

        return self.generate_response(prompt)

    def classify_email(self, email_content):
        """Classify email priority and category"""
        prompt = f"""Analyze the following email and classify it:

        {email_content}
        
        Provide:
        1. Priority (High/Medium/Low)
        2. Category (Work/Personal/Marketing/Urgent/Information)
        3. Brief reasoning
        
        Format: Priority: X, Category: Y, Reason: Z"""

        return self.generate_response(prompt)

    def improve_email(self, email_draft):
        """Improve email grammar and tone"""
        prompt = f"""Improve the following email draft by correcting grammar, improving clarity, and maintaining professional tone:
        
        {email_draft}
        
        Provide the improved version."""

        return self.generate_response(prompt)

    def extract_action_items(self, email_content):
        """Extract action items from email"""
        prompt = f"""Extract all action items and tasks from the following email:
        
        {email_content}
        
        List each action item clearly."""

        return self.generate_response(prompt)

# Initialize email assistant
email_assistant = EmailAssistant()

# Routes
@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')

@app.route('/compose')
def compose():
    """Compose email page"""
    return render_template(compose_email)

@app.route('/api/compose', methods=['POST'])
def api_consume():
    """API endpoint to compose email using AI"""
    data = request.json
    subject = data.get('subject', '')
    recipient = data.get('recipinet', '')
    key_points = data.get('key_points', '')
    tone = data.get('tone', 'professional')

    email_content = email_assistant.compose_email(subject, recipient, key_points, tone)

    return jsonify({
        'success': True,
        'email': email_content,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/reply', methods=['POST'])
def api_reply():
    """API endpoint to generate email reply"""
    data = request.json
    original_email = data.get('original_email', '')
    reply_points= data.get('reply_points')
    tone = data.get('tone', 'professional')

    reply_content = email_assistant.reply_to_email(original_email, reply_points, tone)

    return jsonify({
        'success': True,
        'reply': reply_content,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/summarize', methods=['POST'])
def api_summarize():
    """API endpoint to summarize email"""
    data = request.json
    email_content = data.get('email_content', '')

    summary = email_assistant.summarize_email(email_content)

    return jsonify({
        'success': True,
        'summary': summary,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/classify', methods=['POST'])
def api_classify():
    """API endpoint to classify email"""
    data = request.json
    email_content = data.get('email_content', '')

    classification = email_assistant.classify_email(email_content)

    return jsonify({
        'success': True,
        'classification': classification,
        'timestamp': datetime.now().isoformat
    })

@app.route('/api/improve', methods=['POST'])
def api_improve():
    """API endpoint to improve email draft"""
    data = request.json
    email_draft = data.get('email_draft', '')

    improved = email_assistant.improve_email(email_draft)

    return jsonify({
        'success': True,
        'improved': improved,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/extract-actions', methods=['POST'])
def api_extract_actions():
    """API endpoint to extract action items"""
    data = request.json
    email_content = data.get('email_content', '')

    action_items = email_assistant.extract_action_items(email_content)

    return jsonify({
        'success': True,
        'action_items': action_items,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/chat', methods=['POST'])
def api_chat():
    """Generic chat endpoint for custom queries"""
    data = request.json
    prompt = data.get('prompt', '')
    context = data.get('context', '')

    response = email_assistant.generate_response(prompt, context)

    return jsonify({
        'success': True,
        'response': response,
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)