import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class SkillExtractor:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def extract_skills_batch(self, job_descriptions):
        if not self.client.api_key:
            print("Warning: OPENAI_API_KEY not set. Returning dummy skills.")
            return [["Python", "Mock Skill"]] * len(job_descriptions)

        prompt = """
        You are a technical recruiter. Extract all the programming languages, tools, and technical skills mentioned in the following job descriptions.
        
        Job Descriptions:
        {jobs}
        
        Return exactly a JSON object containing a key 'skills_per_job' which is a list of lists of strings. The outer list should correspond to the jobs in order.
        Example:
        {{
            "skills_per_job": [
                ["React", "Node"],
                ["Python", "AWS"]
            ]
        }}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt.format(jobs=json.dumps(job_descriptions))}],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return data.get("skills_per_job", [[] for _ in job_descriptions])
        except Exception as e:
            print(f"Error during extraction: {e}")
            return [[] for _ in job_descriptions]
