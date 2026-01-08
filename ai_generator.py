# """
# Optional AI-powered job recommendation generator using OpenAI API.
# This module provides functionality to generate personalized job recommendations.
# """

# import logging
# from typing import List, Dict, Optional

# logger = logging.getLogger(__name__)


# class AIGenerator:
#     """AI-powered job recommendation generator."""
    
#     def __init__(self, api_key: str, model: str = 'gpt-3.5-turbo'):
#         """
#         Initialize the AI generator.
        
#         Args:
#             api_key: OpenAI API key
#             model: Model to use for generation (default: gpt-3.5-turbo)
#         """
#         self.api_key = api_key
#         self.model = model
        
#         try:
#             import openai
#             openai.api_key = api_key
#             self.openai = openai
#         except ImportError:
#             logger.warning("OpenAI package not installed. AI features will be disabled.")
#             self.openai = None
    
#     def generate_recommendation(
#         self, 
#         jobs: List[Dict], 
#         user_profile: Optional[Dict] = None
#     ) -> Optional[str]:
#         """
#         Generate a personalized job recommendation based on jobs and user profile.
        
#         Args:
#             jobs: List of job dictionaries
#             user_profile: Optional user profile with skills, experience, etc.
            
#         Returns:
#             AI-generated recommendation text or None if API unavailable
#         """
#         if not self.openai:
#             logger.warning("OpenAI not available. Cannot generate recommendations.")
#             return None
        
#         try:
#             # Format jobs for the prompt
#             jobs_text = "\n".join([
#                 f"- {job.get('title')} at {job.get('company', 'Unknown')} ({job.get('source')})"
#                 for job in jobs[:10]  # Limit to first 10 jobs
#             ])
            
#             prompt = f"""Based on the following job listings, provide personalized recommendations:

# Jobs:
# {jobs_text}

# """
#             if user_profile:
#                 prompt += f"User Profile: {user_profile}\n\n"
            
#             prompt += "Please provide 2-3 specific job recommendations with reasoning."
            
#             logger.info("Generating AI recommendations...")
            
#             response = self.openai.ChatCompletion.create(
#                 model=self.model,
#                 messages=[
#                     {"role": "system", "content": "You are a helpful job recommendation assistant."},
#                     {"role": "user", "content": prompt}
#                 ],
#                 temperature=0.7,
#                 max_tokens=500
#             )
            
#             return response.choices[0].message.content
            
#         except Exception as e:
#             logger.error(f"Error generating recommendation: {e}")
#             return None
# ai_generator.py
import os
try:
    import openai
except Exception:
    openai = None

def generate_outreach_openai(job_title, company, job_text, openai_api_key):
    if openai is None:
        raise RuntimeError("openai package not installed")

    openai.api_key = openai_api_key
    prompt = f"""
Write a concise, professional outreach message (2-4 short paragraphs) tailored to a job posting.
Job title: {job_title}
Company: {company}
Posting text: {job_text}
Include an opening line that mentions 2 relevant skills (e.g., Java, React), and a closing asking about next steps.
Keep it friendly and short.
"""
    resp = openai.ChatCompletion.create(
        model="gpt-4o-mini", # replace with available model or use gpt-4o if not available
        messages=[{"role": "user", "content": prompt}],
        max_tokens=300,
        temperature=0.6
    )
    return resp['choices'][0]['message']['content'].strip()
