"""
Interview Preparation Roadmap Generator - Web Application
Flask-based web interface for the multi-agent AI system

Author: Aaryan Singh
"""

from flask import Flask, render_template, request, jsonify
import os
import json
from interview_prep_agent import InterviewPrepAgent

app = Flask(__name__)

# Initialize the agent (will be done when API key is available)
agent = None

def get_agent():
    """Get or create the interview prep agent"""
    global agent
    if agent is None:
        api_key = os.environ.get('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("GOOGLE_API_KEY environment variable not set")
        agent = InterviewPrepAgent(api_key)
    return agent

@app.route('/')
def home():
    """Render the main page"""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_roadmap():
    """API endpoint to generate roadmap"""
    try:
        data = request.get_json()

        company = data.get('company', '').strip()
        role = data.get('role', '').strip()
        job_description = data.get('job_description', '').strip()

        if not company or not role or not job_description:
            return jsonify({
                'success': False,
                'error': 'Please provide company, role, and job description'
            })

        # Get the agent and generate roadmap
        prep_agent = get_agent()
        roadmap = prep_agent.generate_roadmap(company, role, job_description)

        return jsonify({
            'success': True,
            'roadmap': roadmap
        })

    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)