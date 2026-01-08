# """RSS Feed Adapter for fetching job listings from RSS feeds."""

# import feedparser
# import logging
# from typing import List, Dict

# logger = logging.getLogger(__name__)


# class RSSAdapter:
#     """Adapter for fetching job listings from RSS feeds."""
    
#     def __init__(self):
#         """Initialize the RSS adapter."""
#         pass
    
#     def fetch(self, feed_url: str) -> List[Dict]:
#         """
#         Fetch jobs from an RSS feed.
        
#         Args:
#             feed_url: URL of the RSS feed
            
#         Returns:
#             List of job dictionaries
#         """
#         try:
#             logger.info(f"Parsing RSS feed: {feed_url}")
#             feed = feedparser.parse(feed_url)
            
#             if feed.bozo:
#                 logger.warning(f"Feed parsing error: {feed.bozo_exception}")
            
#             jobs = []
#             for entry in feed.entries:
#                 job = {
#                     'title': entry.get('title', 'N/A'),
#                     'link': entry.get('link', ''),
#                     'description': entry.get('description', ''),
#                     'published': entry.get('published', ''),
#                     'source': 'RSS',
#                 }
#                 jobs.append(job)
            
#             return jobs
            
#         except Exception as e:
#             logger.error(f"Error fetching RSS feed {feed_url}: {e}")
#             return []


# adapters/rss_adapter.py
import feedparser
from datetime import datetime

def fetch_rss(url):
    feed = feedparser.parse(url)
    entries = []
    for e in feed.entries:
        entries.append({
            "title": e.get("title", ""),
            "summary": e.get("summary", ""),
            "link": e.get("link", ""),
            "published": e.get("published", "") or e.get("updated", ""),
            "raw": e
        })
    return entries
