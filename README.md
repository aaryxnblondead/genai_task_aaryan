# Interview Preparation Roadmap Generator
**Multi-Agent AI System for Job Description Analysis**

## Overview

This AI Agent takes a company's name, role, and job description (JD) as input and generates a comprehensive preparation roadmap for that specific role. The system uses a **multi-agent architecture** where specialized agents work together to parse job descriptions, research interview processes, and build structured roadmaps.

## 🌟 Features

- **Intelligent JD Parsing**: Extracts technical skills, soft skills, tools, domain knowledge, and responsibilities
- **Company-Specific Intelligence**: Pre-configured knowledge for major tech companies (Google, Amazon, Microsoft, Meta)
- **AI-Powered Inference**: Uses Gemini API to infer interview processes for unknown companies
- **Multi-Agent Architecture**: Three specialized agents collaborate to generate comprehensive roadmaps
- **Structured JSON Output**: Clean, parseable output format for easy integration
- **Web Search Capabilities**: Can be extended to fetch real-time company interview data

## 🏗️ Architecture

### Multi-Agent System Design

┌─────────────────────────────────────────────────┐
│ InterviewPrepAgent (Orchestrator) │
│ Coordinates All Agents │
└─────────┬──────────────┬────────────┬───────────┘
│ │ │
▼ ▼ ▼
┌─────────────┐ ┌──────────────┐ ┌──────────────┐
│JDParserAgent│ │InterviewProc │ │RoadmapBuilder│
│ │ │ essAgent │ │ Agent │
│- Extracts │ │- Researches │ │- Structures │
│ skills │ │ company │ │ rounds │
│- Identifies │ │ patterns │ │- Orders │
│ tools │ │- Infers │ │ topics │
│- Maps │ │ difficulty │ │- Estimates │
│ keywords │ │ │ │ timeline │
└─────────────┘ └──────────────┘ └──────────────┘
│ │ │
└─────────────────┴─────────────────┘
│
▼
┌────────────────────────┐
│ Structured JSON │
│ Preparation Roadmap │
└────────────────────────┘

### Agent Responsibilities

#### 1. **JDParserAgent**
- Parses job descriptions using NLP
- Extracts: technical skills, soft skills, tools, domain knowledge, responsibilities
- Maps keywords to interview topics (e.g., "REST APIs" → "Backend Development")
- Uses Gemini API for intelligent extraction

#### 2. **InterviewProcessAgent**
- Maintains database of company-specific interview patterns
- Infers interview rounds based on company and role
- Predicts difficulty levels (Easy, Medium, Hard)
- Estimates preparation timeline

#### 3. **RoadmapBuilderAgent**
- Generates structured roadmap with all interview rounds
- Organizes topics by round type (MCQ, Coding, System Design, HR)
- Determines optimal preparation order
- Provides key skills and estimated timelines

## 📋 Requirements

- Python 3.8+
- Google Gemini API key

### Python Dependencies
pip install google-generativeai requests

## 🚀 Deployment Options

### Quick Deploy with Script

For Vercel deployment, you can use the included deployment script:

```bash
chmod +x deploy.sh
./deploy.sh
```

This will automatically install dependencies, set up Vercel, and deploy your app.

### Manual Vercel Deployment

1. **Install Vercel CLI**:
   ```bash
   npm install -g vercel
   ```

2. **Deploy**:
   ```bash
   vercel
   ```

3. **Set environment variable**:
   ```bash
   vercel env add GOOGLE_API_KEY
   ```

The `vercel.json` file is already configured for optimal deployment.

### Heroku Deployment

The `Procfile` is included for Heroku deployment:

1. **Install Heroku CLI**
2. **Create app**:
   ```bash
   heroku create your-app-name
   ```
3. **Set API key**:
   ```bash
   heroku config:set GOOGLE_API_KEY=your-key-here
   ```
4. **Deploy**:
   ```bash
   git push heroku main
   ```

### Railway/Render Deployment

Both platforms support direct GitHub integration. Just connect your repository and they'll handle the deployment automatically.

## ⚠️ GitHub Pages Limitation

**GitHub Pages only supports static websites** (HTML, CSS, JS). Since your app uses Flask (Python backend) for AI processing, it cannot be deployed directly to GitHub Pages. You need a platform that supports Python runtime.

## 🔧 Local Development

The web application provides a beautiful, modern interface with:

- **Interactive Form**: Easy input for company, role, and job description
- **Real-time Generation**: Live progress indicators during roadmap creation
- **Visual Roadmap Display**: Beautiful cards showing interview rounds, topics, and skills
- **Download Functionality**: Export your roadmap as JSON
- **Responsive Design**: Works perfectly on desktop and mobile devices
- **Modern UI**: Clean, professional design with smooth animations

### Web App Screenshots

The web interface includes:
- Company and role input fields
- Large job description textarea
- Animated loading states with progress steps
- Color-coded interview rounds (Coding, System Design, MCQ, HR)
- Skill tags and preparation order
- One-click JSON download

## 💻 Usage

### Basic Usage

from interview_prep_agent import InterviewPrepAgent

Initialize agent with API key
agent = InterviewPrepAgent(api_key="your-gemini-api-key")

Define inputs
company_name = "Google"
role = "SDE-1"
job_description = """
Your job description here...
"""

Generate roadmap
roadmap = agent.generate_roadmap(company_name, role, job_description)

Save to file
agent.save_roadmap(roadmap, "roadmap_google_sde1.json")

### Programmatic Integration

import json
from interview_prep_agent import InterviewPrepAgent

Initialize
agent = InterviewPrepAgent(api_key=os.environ['GOOGLE_API_KEY'])

Generate multiple roadmaps
companies_roles = [
("Google", "SDE-1", jd_google),
("Amazon", "Backend Developer", jd_amazon),
("Microsoft", "Software Engineer", jd_microsoft)
]

for company, role, jd in companies_roles:
roadmap = agent.generate_roadmap(company, role, jd)
filename = f"roadmap_{company.lower()}{role.replace(' ', '')}.json"
agent.save_roadmap(roadmap, filename)

## 📤 Output Format

### Example Output JSON

{
"company": "Google",
"role": "SDE-1",
"rounds": [
{
"type": "Coding",
"topics": ["Arrays", "Dynamic Programming", "Graphs", "Trees", "Strings"]
},
{
"type": "System Design",
"topics": ["Scalability", "Distributed Systems", "Microservices"]
},
{
"type": "HR",
"topics": ["Behavioral Questions", "Communication", "Googleyness"]
}
],
"difficulty": "Hard",
"recommended_order": ["DSA", "Coding", "System Design", "Behavioral"],
"estimated_prep_time_weeks": 6,
"key_skills": ["Python", "Java", "Algorithms", "System Design", "REST APIs"]
}

## 🧠 How It Works

### Step-by-Step Process

1. **Input Processing**
   - User provides: Company Name, Role, Job Description
   - System validates and preprocesses inputs

2. **JD Parsing (Agent 1)**
   - Gemini API analyzes job description
   - Extracts skills, tools, and requirements
   - Categorizes information into structured format

3. **Interview Process Research (Agent 2)**
   - Checks database for company-specific patterns
   - Falls back to AI inference if company unknown
   - Determines rounds, difficulty, and focus areas

4. **Roadmap Generation (Agent 3)**
   - Maps extracted skills to interview rounds
   - Structures topics by round type
   - Determines optimal preparation order
   - Generates final JSON output

5. **Output & Storage**
   - Saves structured JSON file
   - Returns roadmap dictionary for programmatic use

## 🎯 Skill Extraction Logic

The system intelligently maps skills to interview round types:

| Skill Keywords | Round Type |
|---------------|------------|
| arrays, strings, linked list, trees, graphs, DP | **Coding** |
| OS, DBMS, networks, OOPS | **MCQ** |
| system design, scalability, HLD, LLD | **System Design** |
| behavioral, leadership, communication | **HR** |

## 🏢 Pre-Configured Companies

The agent has built-in knowledge for:

### Google
- **Difficulty**: Hard
- **Rounds**: 6 (Phone + 4 Technical + Behavioral)
- **Focus**: Algorithms, Data Structures, System Design
- **Duration**: 6 weeks

### Amazon
- **Difficulty**: Medium-Hard
- **Rounds**: 7 (OA + Phone + 4 Onsite + Bar Raiser)
- **Focus**: Leadership Principles, DSA, System Design
- **Duration**: 4 weeks

### Microsoft
- **Difficulty**: Medium
- **Rounds**: 6 (Recruiter + Phone + 4 Onsite)
- **Focus**: Algorithms, System Design, Azure
- **Duration**: 3 weeks

### Meta (Facebook)
- **Difficulty**: Hard
- **Rounds**: 5 (Phone + 3 Technical + Behavioral)
- **Focus**: Coding Patterns, System Design
- **Duration**: 5 weeks

## 🔧 Customization

### Adding New Companies

In InterviewProcessAgent class
self.company_patterns["your_company"] = {
"difficulty": "Medium",
"typical_rounds": ["Round 1", "Round 2", "Round 3"],
"focus": ["Topic 1", "Topic 2"],
"avg_process_weeks": 4
}

### Extending Skill Mapping

In RoadmapBuilderAgent class
self.topic_mapping["your_keyword"] = "Round Type"

## 📊 Demo Examples

The script includes two built-in examples:

1. **Google SDE-1**: Full-stack software engineering role
2. **Amazon Backend Developer**: Backend-focused role with AWS

Run the script to see both examples in action:

python interview_prep_agent.py

This will generate:
- `roadmap_google_sde1.json`
- `roadmap_amazon_backend.json`

## 🚀 Bonus Features

### Multi-Agent Flow
✅ **Implemented**: JD Parser → Interview Process → Roadmap Builder

### JSON Output
✅ **Implemented**: Structured, parseable JSON format

### Web Search Integration
⚠️ **Partially Implemented**: Framework supports integration with search APIs

### Rate Limiting
✅ **Implemented**: Built-in delays between API calls

## 📝 Code Structure

interview_prep_agent.py
│
├── InterviewRound (Dataclass)
├── PreparationRoadmap (Dataclass)
│
├── JDParserAgent
│ ├── parse_job_description()
│ └── _fallback_extraction()
│
├── InterviewProcessAgent
│ ├── get_interview_process()
│ ├── _customize_for_role()
│ └── _infer_process_with_ai()
│
├── RoadmapBuilderAgent
│ ├── build_roadmap()
│ ├── _determine_round_type()
│ └── _get_preparation_order()
│
├── InterviewPrepAgent (Orchestrator)
│ ├── generate_roadmap()
│ └── save_roadmap()
│
└── main() [Demo function]

## 🎓 Technical Highlights

- **LLM Integration**: Uses Google Gemini Pro for intelligent analysis
- **Structured Output**: Generates clean JSON without markdown artifacts
- **Error Handling**: Fallback mechanisms for robust operation
- **Modular Design**: Easy to extend and customize
- **Type Safety**: Uses Python dataclasses for type hints

## 🔍 Reasoning Process

### How the Agent "Thinks"

1. **Contextual Analysis**: Understands job description in context of role and company
2. **Pattern Recognition**: Matches skills to known interview patterns
3. **Intelligent Inference**: Uses AI when pre-configured data unavailable
4. **Priority Ordering**: Optimizes preparation sequence based on importance
5. **Validation**: Cross-references outputs for consistency

## 🐛 Troubleshooting

### Common Issues

**Issue**: JSON parsing errors
- **Solution**: Script includes fallback extraction method

**Issue**: API rate limits
- **Solution**: Built-in delays between calls (adjustable)

**Issue**: Missing API key
- **Solution**: Script prompts for manual entry if env variable not set

## 📚 References

- [Google Gemini API Documentation](https://ai.google.dev/docs)
- [LangChain Multi-Agent Systems](https://python.langchain.com/docs/)
- Company interview patterns researched from:
  - interviewing.io
  - Glassdoor
  - Blind
  - LeetCode discussions

## 👨‍💻 Author

**Aaryan Singh**
- Third-year Computer Science Engineering Student
- Specialization: NLP, AI Agents, LLM Integration
- Project: GenAI Internship Task - Isaii

## 📄 License

This project is created for educational and demonstration purposes.

## 🙏 Acknowledgments

- Google Gemini API for LLM capabilities
- Interview data aggregated from public sources
- FAANG interview preparation communities

---

**Note**: This is a demonstration project showcasing multi-agent AI system design and LLM integration capabilities.
