# Quick Start Guide
## Interview Preparation Roadmap Generator

### 🚀 Get Started in 3 Minutes

#### Step 1: Install Dependencies
pip install google-generativeai requests

#### Step 2: Get Gemini API Key
1. Visit: https://aistudio.google.com/app/apikey
2. Click "Create API Key"
3. Copy your key

#### Step 3: Set Environment Variable
**Linux/Mac:**
export GOOGLE_API_KEY="your-key-here"

**Windows (CMD):**
set GOOGLE_API_KEY=your-key-here

**Windows (PowerShell):**
$env:GOOGLE_API_KEY="your-key-here"

#### Step 4: Run the Agent
python interview_prep_agent.py

That's it! The agent will generate two example roadmaps automatically.

---

## 📝 Using with Your Own Job Descriptions

### Option 1: Python Script

from interview_prep_agent import InterviewPrepAgent
import os

Initialize
agent = InterviewPrepAgent(api_key=os.environ['GOOGLE_API_KEY'])

Your inputs
company = "Your Company"
role = "Your Role"
jd = """
Your job description here...
"""

Generate
roadmap = agent.generate_roadmap(company, role, jd)

Save
agent.save_roadmap(roadmap, f"roadmap_{company}_{role}.json")

---

## 🎯 Key Features

✅ Multi-agent architecture (3 specialized agents)  
✅ Intelligent JD parsing with NLP  
✅ Company-specific interview patterns  
✅ AI-powered inference for unknown companies  
✅ Structured JSON output  
✅ Batch processing support  

---

## 📊 Output Structure

Your roadmap will include:
- Interview rounds and topics
- Difficulty level
- Recommended preparation order
- Estimated prep time
- Key skills to focus on

---

## 🆘 Troubleshooting

**Problem**: `ModuleNotFoundError`  
**Solution**: Run `pip install google-generativeai requests`

**Problem**: API key error  
**Solution**: Make sure GOOGLE_API_KEY is set correctly

**Problem**: JSON parsing errors  
**Solution**: The agent has built-in fallback mechanisms

---

Ready to generate your first roadmap? Run the script now!

python interview_prep_agent.py

📋 STEP 3: Final Project Structure
Your directory should look like this:

interview-prep-agent/
│
├── interview_prep_agent.py          # Main agent script
├── requirements.txt                 # Dependencies
├── .gitignore                       # Git ignore rules
├── README.md                        # Main documentation
├── QUICKSTART.md                    # Quick start guide
│
├── examples/
│   ├── example_output_google.json   # Example output 1
│   ├── example_output_amazon.json   # Example output 2
│
└── (Generated after running)
    ├── roadmap_google_sde1.json
    └── roadmap_amazon_backend.json
