# """Remotive API Adapter for fetching remote job listings."""

# import requests
# import logging
# from typing import List, Dict

# logger = logging.getLogger(__name__)


# class RemotiveAdapter:
#     """Adapter for fetching job listings from Remotive API."""
    
#     def __init__(self, config: Dict = None):
#         """
#         Initialize the Remotive adapter.
        
#         Args:
#             config: Configuration dictionary with API settings
#         """
#         self.config = config or {}
#         self.base_url = self.config.get('base_url', 'https://remotive.com/api/remote-jobs')
    
#     def fetch(self, category: str = None) -> List[Dict]:
#         """
#         Fetch jobs from Remotive API.
        
#         Args:
#             category: Optional job category filter
            
#         Returns:
#             List of job dictionaries
#         """
#         try:
#             params = {}
#             if category:
#                 params['category'] = category
            
#             logger.info(f"Fetching from Remotive API: {self.base_url}")
#             response = requests.get(self.base_url, params=params, timeout=10)
#             response.raise_for_status()
            
#             data = response.json()
#             jobs = []
            
#             for job_data in data.get('jobs', []):
#                 job = {
#                     'title': job_data.get('title', 'N/A'),
#                     'link': job_data.get('url', ''),
#                     'company': job_data.get('company_name', ''),
#                     'description': job_data.get('description', ''),
#                     'job_type': job_data.get('job_type', ''),
#                     'salary': job_data.get('salary', ''),
#                     'published': job_data.get('published_at', ''),
#                     'source': 'Remotive',
#                 }
#                 jobs.append(job)
            
#             return jobs
            
#         except requests.RequestException as e:
#             logger.error(f"Error fetching from Remotive API: {e}")
#             return []
#         except Exception as e:
#             logger.error(f"Unexpected error in Remotive adapter: {e}")
#             return []
# adapters/remotive_adapter.py
import requests

def fetch_remotive(keyword=None):
    # Public Remotive API (remote jobs). We'll request all jobs and filter locally.
    url = "https://remotive.io/api/remote-jobs"
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    data = resp.json()
    entries = []
    for job in data.get("jobs", []):
        entries.append({
            "title": job.get("title"),
            "company": job.get("company_name"),
            "link": job.get("url"),
            "description": job.get("description"),
            "published": job.get("publication_date"),
            "raw": job
        })
    return entries
