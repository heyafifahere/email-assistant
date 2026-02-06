#!/usr/bin/env python3
"""
Example API client for Email Assistant
Demonstrates how to interact with the email assistant programmatically
"""

import requests
import json

class EmailAssistantClient:
    """Client for interacting with Email Assistant API"""
    
    def __init__(self, base_url='http://localhost:5000'):
        self.base_url = base_url
    
    def compose_email(self, subject, recipient, key_points, tone='professional'):
        """Compose a new email"""
        endpoint = f'{self.base_url}/api/compose'
        data = {
            'subject': subject,
            'recipient': recipient,
            'key_points': key_points,
            'tone': tone
        }
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['email']
        else:
            raise Exception(f"API Error: {response.status_code}")
    
    def reply_to_email(self, original_email, reply_points, tone='professional'):
        """Generate a reply to an email"""
        endpoint = f'{self.base_url}/api/reply'
        data = {
            'original_email': original_email,
            'reply_points': reply_points,
            'tone': tone
        }
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['reply']
        else:
            raise Exception(f"API Error: {response.status_code}")
    
    def summarize_email(self, email_content):
        """Summarize an email"""
        endpoint = f'{self.base_url}/api/summarize'
        data = {'email_content': email_content}
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['summary']
        else:
            raise Exception(f"API Error: {response.status_code}")
    
    def classify_email(self, email_content):
        """Classify an email"""
        endpoint = f'{self.base_url}/api/classify'
        data = {'email_content': email_content}
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['classification']
        else:
            raise Exception(f"API Error: {response.status_code}")
    
    def improve_email(self, email_draft):
        """Improve an email draft"""
        endpoint = f'{self.base_url}/api/improve'
        data = {'email_draft': email_draft}
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['improved']
        else:
            raise Exception(f"API Error: {response.status_code}")
    
    def extract_actions(self, email_content):
        """Extract action items from an email"""
        endpoint = f'{self.base_url}/api/extract-actions'
        data = {'email_content': email_content}
        
        response = requests.post(endpoint, json=data)
        if response.status_code == 200:
            return response.json()['action_items']
        else:
            raise Exception(f"API Error: {response.status_code}")


def example_usage():
    """Example usage of the Email Assistant API Client"""
    
    # Initialize client
    client = EmailAssistantClient()
    
    print("=" * 60)
    print("Email Assistant API Client - Examples")
    print("=" * 60)
    
    # Example 1: Compose an email
    print("\n1. Composing an email...")
    try:
        email = client.compose_email(
            subject="Project Update",
            recipient="Team",
            key_points="Project is 80% complete. Need feedback on design. Meeting next Tuesday.",
            tone="professional"
        )
        print(f"\nComposed Email:\n{email}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 2: Summarize an email
    print("\n" + "=" * 60)
    print("\n2. Summarizing an email...")
    long_email = """
    Dear Team,
    
    I wanted to update everyone on the progress of the Q4 project. 
    We've successfully completed the initial design phase and are now 
    moving into development. The stakeholders were very pleased with 
    the mockups presented last week.
    
    However, we've encountered some technical challenges with the 
    database integration that might delay our timeline by a week. 
    The development team is working on alternative solutions.
    
    Please review the attached documents and provide feedback by 
    Friday. We'll have a team meeting next Tuesday to discuss next steps.
    
    Best regards,
    John
    """
    
    try:
        summary = client.summarize_email(long_email)
        print(f"\nSummary:\n{summary}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 3: Reply to an email
    print("\n" + "=" * 60)
    print("\n3. Generating a reply...")
    original = "Can we schedule a meeting to discuss the project timeline?"
    
    try:
        reply = client.reply_to_email(
            original_email=original,
            reply_points="Agree to meeting. Suggest Tuesday at 2 PM. Will send calendar invite.",
            tone="friendly"
        )
        print(f"\nReply:\n{reply}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 4: Classify an email
    print("\n" + "=" * 60)
    print("\n4. Classifying an email...")
    urgent_email = "URGENT: Server down! Customers cannot access the application. Please respond immediately."
    
    try:
        classification = client.classify_email(urgent_email)
        print(f"\nClassification:\n{classification}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 5: Improve an email
    print("\n" + "=" * 60)
    print("\n5. Improving an email draft...")
    draft = "hey can u send me the report i need it asap thanks"
    
    try:
        improved = client.improve_email(draft)
        print(f"\nOriginal:\n{draft}\n\nImproved:\n{improved}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Example 6: Extract action items
    print("\n" + "=" * 60)
    print("\n6. Extracting action items...")
    email_with_tasks = """
    Following up on our meeting:
    - Please review the proposal by Friday
    - John will send the budget breakdown by EOD tomorrow
    - Everyone should complete the training module by next week
    - Schedule a follow-up meeting for next month
    """
    
    try:
        actions = client.extract_actions(email_with_tasks)
        print(f"\nAction Items:\n{actions}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == '__main__':
    example_usage()