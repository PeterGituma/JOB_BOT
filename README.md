# Job Bot

A Python-based job scraper that aggregates job listings from multiple sources (RSS feeds and Remotive API) and optionally generates personalized job recommendations using AI.

## Features

- Scrape job listings from RSS feeds
- Fetch jobs from Remotive API
- Optional AI-powered job recommendations
- Scheduled weekly runs via GitHub Actions
- Easy configuration with YAML

## Installation

1. Clone the repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure `config.yaml` with your preferences

## Configuration

See `config.yaml` for configuration options including:

- RSS feed URLs
- API keys (optional for AI features)
- Output preferences

## Usage

```bash
python main.py
```

## GitHub Actions

The bot runs weekly via GitHub Actions. Check `.github/workflows/weekly-run.yml` for the schedule.

## License

MIT
