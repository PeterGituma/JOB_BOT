"""Adapters module for fetching job listings from various sources."""

from .rss_adapter import RSSAdapter
from .remotive_adapter import RemotiveAdapter

__all__ = ['RSSAdapter', 'RemotiveAdapter']
