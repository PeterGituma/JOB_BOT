# main.py
import yaml
import re
import smtplib
import os
import argparse
from email.mime.text import MIMEText
from datetime import datetime
from adapters.rss_adapter import fetch_rss
from adapters.remotive_adapter import fetch_remotive

# Load config
def load_config(path="config.yaml"):
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def text_matches_keywords(text, keywords):
    t = (text or "").lower()
    for k in keywords:
        if k.lower() in t:
            return True
    return False

def collect_jobs(cfg):
    jobs = []
    # RSS sources
    for rss in cfg.get("sources", {}).get("rss", []):
        try:
            jobs += fetch_rss(rss)
        except Exception as e:
            print(f"RSS fetch failed for {rss}: {e}")

    # Remotive
    if cfg.get("sources", {}).get("remotive"):
        try:
            jobs += fetch_remotive()
        except Exception as e:
            print("Remotive fetch failed:", e)

    # Deduplicate by link/title
    seen = set()
    unique = []
    for j in jobs:
        link = j.get("link") or j.get("raw", {}).get("url") or j.get("raw", {}).get("guid")
        key = (j.get("title","")[:120], link)
        if key in seen:
            continue
        seen.add(key)
        unique.append(j)
    return unique

def filter_jobs(jobs, keywords):
    matched = []
    for j in jobs:
        text = " ".join([str(j.get("title","")), str(j.get("summary","") or j.get("description","") or "")])
        if text_matches_keywords(text, keywords):
            matched.append(j)
    return matched

def generate_message(job, template):
    title = job.get("title", "Role")
    company = job.get("company", "")
    link = job.get("link", job.get("raw", {}).get("url",""))
    subj = template["subject"].format(title=title, company=company)
    body = template["body"].format(
        title=title,
        company=company,
        link=link,
        contact_name="Hiring Manager"
    )
    return subj, body

def send_email(smtp_server, smtp_port, smtp_from, smtp_password, to, subject, body):
    msg = MIMEText(body)
    msg['Subject'] = subject
    msg['From'] = smtp_from
    msg['To'] = to
    with smtplib.SMTP_SSL(smtp_server, smtp_port) as s:
        s.login(smtp_from, smtp_password)
        s.sendmail(smtp_from, [to], msg.as_string())

def main(config_path="config.yaml"):
    cfg = load_config(config_path)
    keywords = cfg.get("keywords", [])
    jobs = collect_jobs(cfg)
    matches = filter_jobs(jobs, keywords)

    # Build report
    if not matches:
        report = "No new jobs matched this week."
    else:
        parts = []
        for j in matches:
            subj, body = generate_message(j, cfg.get("templates", {}).get("outreach"))
            parts.append(f"Title: {j.get('title')}\nCompany: {j.get('company','')}\nLink: {j.get('link')}\n\nSuggested Subject: {subj}\nSuggested Message:\n{body}\n---\n")
        report = "\n\n".join(parts)

    # Send email
    email_cfg = cfg.get("email", {})
    smtp_from = email_cfg.get("from")
    smtp_password = os.environ.get("SMTP_APP_PASSWORD")  # do not store password in config
    if not smtp_password:
        print("Warning: SMTP_APP_PASSWORD not set in environment. Printing report instead.")
        print(report)
        return

    try:
        send_email(
            smtp_server=email_cfg.get("smtp_server"),
            smtp_port=email_cfg.get("smtp_port"),
            smtp_from=smtp_from,
            smtp_password=smtp_password,
            to=email_cfg.get("to"),
            subject=f"Weekly Job Report — {datetime.now().strftime('%Y-%m-%d')}",
            body=report
        )
        print("Email sent.")
    except Exception as e:
        print("Failed to send email:", e)
        print("Report below:\n")
        print(report)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()
    main(args.config)
