"""
Interview Preparation Roadmap Generator
Multi-Agent AI System for Job Description Analysis

Author: Aaryan Singh
Description: This agent takes company name, role, and JD to generate a structured preparation roadmap
"""

import os
import json
import re
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
import time

# For Gemini API integration
try:
    import google.generativeai as genai
except ImportError:
    print("Installing required packages...")
    os.system("pip install google-generativeai requests")
    import google.generativeai as genai

import requests


@dataclass
class InterviewRound:
    """Represents a single interview round"""
    type: str
    topics: List[str]
    duration_minutes: Optional[int] = None
    difficulty: Optional[str] = None


@dataclass
class PreparationRoadmap:
    """Complete preparation roadmap structure"""
    company: str
    role: str
    rounds: List[Dict[str, Any]]
    difficulty: str
    recommended_order: List[str]
    estimated_prep_time_weeks: int
    key_skills: List[str]
    resources: Optional[Dict[str, List[str]]] = None


class JDParserAgent:
    """Agent 1: Parses job description to extract skills, tools, and responsibilities"""
    
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
    
    def parse_job_description(self, jd: str, role: str) -> Dict[str, List[str]]:
        """Extract key information from job description"""
        
        prompt = f"""
        Analyze this job description for the role: {role}
        
        Job Description:
        {jd}
        
        Extract and categorize the following information:
        1. Technical Skills (programming languages, frameworks, technologies)
        2. Soft Skills (communication, leadership, teamwork, etc.)
        3. Tools & Platforms (databases, cloud services, IDEs, etc.)
        4. Domain Knowledge (algorithms, system design, ML, data structures, etc.)
        5. Responsibilities (what the role entails)
        
        Return ONLY a valid JSON object with these exact keys: 
        {{"technical_skills": [], "soft_skills": [], "tools": [], "domain_knowledge": [], "responsibilities": []}}
        
        Do not include any markdown formatting or extra text.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            
            # Clean up the response - remove markdown code blocks if present
            result_text = result_text.replace('```json', '').replace('```', '').strip()
            
            parsed_data = json.loads(result_text)
            print("✓ JD Parser Agent: Successfully extracted skills and requirements")
            return parsed_data
        except json.JSONDecodeError as e:
            print(f"Warning: Could not parse JSON from JD. Using fallback extraction. Error: {e}")
            return self._fallback_extraction(jd)
        except Exception as e:
            print(f"Error in JD parsing: {e}")
            return self._fallback_extraction(jd)
    
    def _fallback_extraction(self, jd: str) -> Dict[str, List[str]]:
        """Fallback method using keyword matching"""
        
        tech_keywords = ['python', 'java', 'javascript', 'react', 'node', 'sql', 'nosql', 
                        'aws', 'azure', 'docker', 'kubernetes', 'ml', 'ai', 'api', 'rest']
        soft_keywords = ['communication', 'leadership', 'teamwork', 'problem-solving', 
                        'analytical', 'collaboration']
        
        jd_lower = jd.lower()
        
        return {
            "technical_skills": [kw for kw in tech_keywords if kw in jd_lower],
            "soft_skills": [kw for kw in soft_keywords if kw in jd_lower],
            "tools": [],
            "domain_knowledge": ["Data Structures", "Algorithms"],
            "responsibilities": ["Software Development"]
        }


class InterviewProcessAgent:
    """Agent 2: Researches and infers company interview process"""
    
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Company-specific interview patterns (from research)
        self.company_patterns = {
            "google": {
                "difficulty": "Hard",
                "typical_rounds": ["Phone Screen", "Technical Interview 1", "Technical Interview 2", 
                                  "Technical Interview 3", "Technical Interview 4", "Behavioral/Googleyness"],
                "focus": ["Algorithms", "Data Structures", "System Design", "Coding"],
                "avg_process_weeks": 6
            },
            "amazon": {
                "difficulty": "Medium-Hard",
                "typical_rounds": ["Online Assessment", "Phone Screen", "Coding Round 1", 
                                  "Coding Round 2", "System Design", "Bar Raiser", "Hiring Manager"],
                "focus": ["Leadership Principles", "DSA", "System Design", "Behavioral"],
                "avg_process_weeks": 4
            },
            "microsoft": {
                "difficulty": "Medium",
                "typical_rounds": ["Recruiter Screen", "Phone Screen", "Onsite Coding 1", 
                                  "Onsite Coding 2", "System Design", "Behavioral"],
                "focus": ["Algorithms", "System Design", "Azure", "Collaboration"],
                "avg_process_weeks": 3
            },
            "meta": {
                "difficulty": "Hard",
                "typical_rounds": ["Phone Screen", "Technical 1", "Technical 2", 
                                  "System Design", "Behavioral"],
                "focus": ["Coding Patterns", "System Design", "Product Sense"],
                "avg_process_weeks": 5
            },
            "default": {
                "difficulty": "Medium",
                "typical_rounds": ["Screening", "Technical Round", "HR Round"],
                "focus": ["DSA", "Technical Skills", "Cultural Fit"],
                "avg_process_weeks": 2
            }
        }
    
    def get_interview_process(self, company_name: str, role: str, parsed_jd: Dict) -> Dict[str, Any]:
        """Get or infer interview process for the company"""
        
        company_key = company_name.lower()
        
        # Check if we have pre-defined pattern
        if any(key in company_key for key in self.company_patterns.keys()):
            for key in self.company_patterns.keys():
                if key in company_key and key != "default":
                    base_pattern = self.company_patterns[key]
                    print(f"✓ Interview Process Agent: Found pattern for {company_name}")
                    return self._customize_for_role(base_pattern, role, parsed_jd)
        
        # Use AI to infer process
        return self._infer_process_with_ai(company_name, role, parsed_jd)
    
    def _customize_for_role(self, base_pattern: Dict, role: str, parsed_jd: Dict) -> Dict[str, Any]:
        """Customize base pattern for specific role"""
        
        # Adjust difficulty based on role level
        if "senior" in role.lower() or "staff" in role.lower():
            base_pattern["difficulty"] = "Hard"
        elif "junior" in role.lower() or "intern" in role.lower():
            base_pattern["difficulty"] = "Easy-Medium"
        
        return base_pattern
    
    def _infer_process_with_ai(self, company_name: str, role: str, parsed_jd: Dict) -> Dict[str, Any]:
        """Use AI to infer interview process"""
        
        prompt = f"""
        Based on industry standards and common practices, infer the interview process for:
        Company: {company_name}
        Role: {role}
        
        Required Skills: {', '.join(parsed_jd.get('technical_skills', [])[:5])}
        
        Provide a typical interview process including:
        1. Number and types of rounds (MCQ, Coding, System Design, HR, etc.)
        2. Overall difficulty level (Easy, Medium, Hard)
        3. Key focus areas
        4. Estimated process duration in weeks
        
        Return ONLY a valid JSON object with this structure:
        {{
            "difficulty": "Medium",
            "typical_rounds": ["Round 1", "Round 2"],
            "focus": ["Area 1", "Area 2"],
            "avg_process_weeks": 3
        }}
        
        Do not include markdown formatting.
        """
        
        try:
            response = self.model.generate_content(prompt)
            result_text = response.text.strip()
            result_text = result_text.replace('``````', '').strip()
            
            inferred = json.loads(result_text)
            print(f"✓ Interview Process Agent: Inferred process for {company_name}")
            return inferred
        except Exception as e:
            print(f"Warning: Could not infer process with AI. Using default pattern. Error: {e}")
            return self.company_patterns["default"]


class RoadmapBuilderAgent:
    """Agent 3: Generates structured preparation roadmap"""
    
    def __init__(self, api_key: str):
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        
        # Topic to round type mapping
        self.topic_mapping = {
            "arrays": "Coding",
            "strings": "Coding",
            "linked list": "Coding",
            "trees": "Coding",
            "graphs": "Coding",
            "dynamic programming": "Coding",
            "dp": "Coding",
            "greedy": "Coding",
            "os": "MCQ",
            "operating system": "MCQ",
            "dbms": "MCQ",
            "database": "MCQ",
            "networks": "MCQ",
            "cn": "MCQ",
            "oops": "MCQ",
            "system design": "System Design",
            "hld": "System Design",
            "lld": "System Design",
            "scalability": "System Design",
            "behavioral": "HR",
            "leadership": "HR",
            "communication": "HR"
        }
    
    def build_roadmap(self, company: str, role: str, parsed_jd: Dict, 
                     interview_process: Dict) -> PreparationRoadmap:
        """Build comprehensive preparation roadmap"""
        
        # Map skills to topics and round types
        rounds_dict = {}
        all_topics = []
        
        # Add technical skills to appropriate rounds
        for skill in parsed_jd.get('technical_skills', []) + parsed_jd.get('domain_knowledge', []):
            skill_lower = skill.lower()
            round_type = self._determine_round_type(skill_lower)
            
            if round_type not in rounds_dict:
                rounds_dict[round_type] = []
            rounds_dict[round_type].append(skill)
            all_topics.append(skill)
        
        # Structure rounds
        rounds = []
        for round_type, topics in rounds_dict.items():
            rounds.append({
                "type": round_type,
                "topics": topics[:6]  # Limit topics per round
            })
        
        # Ensure minimum rounds exist
        if not any(r["type"] == "Coding" for r in rounds):
            rounds.append({
                "type": "Coding",
                "topics": ["Arrays", "Strings", "Trees", "Graphs", "Dynamic Programming"]
            })
        
        if not any(r["type"] == "HR" for r in rounds):
            rounds.append({
                "type": "HR",
                "topics": ["Behavioral Questions", "Communication", "Cultural Fit"]
            })
        
        # Determine preparation order
        recommended_order = self._get_preparation_order(rounds, interview_process)
        
        # Extract key skills
        key_skills = (parsed_jd.get('technical_skills', [])[:5] + 
                     parsed_jd.get('domain_knowledge', [])[:3])
        
        # Build final roadmap
        roadmap = PreparationRoadmap(
            company=company,
            role=role,
            rounds=rounds,
            difficulty=interview_process.get('difficulty', 'Medium'),
            recommended_order=recommended_order,
            estimated_prep_time_weeks=interview_process.get('avg_process_weeks', 4),
            key_skills=key_skills
        )
        
        print(f"✓ Roadmap Builder Agent: Generated roadmap with {len(rounds)} rounds")
        return roadmap
    
    def _determine_round_type(self, skill: str) -> str:
        """Determine which round type a skill belongs to"""
        
        for keyword, round_type in self.topic_mapping.items():
            if keyword in skill:
                return round_type
        
        # Default classification
        if any(word in skill for word in ['design', 'architecture', 'scale']):
            return "System Design"
        elif any(word in skill for word in ['behavior', 'soft', 'communication']):
            return "HR"
        elif any(word in skill for word in ['test', 'quiz', 'theory']):
            return "MCQ"
        else:
            return "Coding"
    
    def _get_preparation_order(self, rounds: List[Dict], interview_process: Dict) -> List[str]:
        """Determine optimal preparation order"""
        
        # Priority order based on importance
        priority_order = ["DSA", "Coding", "System Design", "Behavioral", "MCQ", "HR"]
        
        round_types = [r["type"] for r in rounds]
        ordered = []
        
        for priority in priority_order:
            if priority in round_types and priority not in ordered:
                ordered.append(priority)
        
        # Add any remaining rounds
        for rt in round_types:
            if rt not in ordered:
                ordered.append(rt)
        
        return ordered


class InterviewPrepAgent:
    """Main orchestrator agent that coordinates all sub-agents"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.jd_parser = JDParserAgent(api_key)
        self.process_agent = InterviewProcessAgent(api_key)
        self.roadmap_builder = RoadmapBuilderAgent(api_key)
    
    def generate_roadmap(self, company_name: str, role: str, job_description: str) -> Dict[str, Any]:
        """Main method to generate preparation roadmap"""
        
        print(f"\n{'='*60}")
        print(f"Generating Interview Preparation Roadmap")
        print(f"Company: {company_name} | Role: {role}")
        print(f"{'='*60}\n")
        
        # Step 1: Parse JD
        print("Step 1: Parsing Job Description...")
        parsed_jd = self.jd_parser.parse_job_description(job_description, role)
        time.sleep(1)  # Rate limiting
        
        # Step 2: Get Interview Process
        print("\nStep 2: Analyzing Interview Process...")
        interview_process = self.process_agent.get_interview_process(company_name, role, parsed_jd)
        time.sleep(1)
        
        # Step 3: Build Roadmap
        print("\nStep 3: Building Preparation Roadmap...")
        roadmap = self.roadmap_builder.build_roadmap(company_name, role, parsed_jd, interview_process)
        
        # Convert to dict
        roadmap_dict = asdict(roadmap)
        
        print(f"\n{'='*60}")
        print("✓ Roadmap Generation Complete!")
        print(f"{'='*60}\n")
        
        return roadmap_dict
    
    def save_roadmap(self, roadmap: Dict[str, Any], filename: str):
        """Save roadmap to JSON file"""
        
        with open(filename, 'w') as f:
            json.dump(roadmap, f, indent=2)
        print(f"✓ Roadmap saved to: {filename}")


# Example usage and demo
def main():
    """Main function demonstrating the agent"""
    
    # Get API key
    api_key = os.environ.get('GOOGLE_API_KEY')
    
    if not api_key:
        print("Please set GOOGLE_API_KEY environment variable")
        print("Get your key from: https://aistudio.google.com/app/apikey")
        api_key = input("Or enter your Gemini API key here: ").strip()
    
    # Initialize agent
    agent = InterviewPrepAgent(api_key)
    
    # Example 1: Google SDE-1
    jd_google = """
    We are looking for a Software Development Engineer to join our team.
    
    Responsibilities:
    - Design, develop, test, deploy, maintain and improve software
    - Manage project priorities, deadlines and deliverables
    - Work with large-scale systems and distributed computing
    
    Requirements:
    - BS degree in Computer Science or related field
    - Experience with data structures and algorithms
    - Proficiency in Python, Java, or C++
    - Knowledge of system design and scalability
    - Experience with REST APIs and microservices
    - Strong problem-solving skills
    """
    
    roadmap1 = agent.generate_roadmap("Google", "SDE-1", jd_google)
    agent.save_roadmap(roadmap1, "roadmap_google_sde1.json")
    
    print("\n" + "="*60 + "\n")
    
    # Example 2: Amazon Backend Developer
    jd_amazon = """
    Amazon is looking for a Backend Developer for our e-commerce platform.
    
    Responsibilities:
    - Build scalable backend services
    - Design and implement RESTful APIs
    - Work with databases (SQL and NoSQL)
    - Optimize application performance
    
    Requirements:
    - 2+ years of backend development experience
    - Strong knowledge of Node.js or Python
    - Experience with AWS services (EC2, S3, Lambda)
    - Understanding of database design (MySQL, MongoDB)
    - Knowledge of data structures, algorithms
    - Experience with Docker and Kubernetes
    - Leadership principles alignment
    """
    
    roadmap2 = agent.generate_roadmap("Amazon", "Backend Developer", jd_amazon)
    agent.save_roadmap(roadmap2, "roadmap_amazon_backend.json")
    
    print("\n" + "="*80)
    print("Demo completed! Check the generated JSON files for full roadmaps.")
    print("="*80)


if __name__ == "__main__":
    main()
