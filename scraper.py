import requests
import os
from datetime import datetime, timezone, timedelta
from dotenv import load_dotenv

load_dotenv()

RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY")

def get_jobs(keyword, location):
    print(f"Searching real jobs for: {keyword} in {location}...")

    url = "https://jsearch.p.rapidapi.com/search"

    querystring = {
        "query": f"{keyword} in {location}",
        "page": "1",
        "num_pages": "1",
        "date_posted": "today",
        "employment_types": "FULLTIME",
        "actively_hiring": "true"
    }

    headers = {
        "X-RapidAPI-Key": RAPIDAPI_KEY,
        "X-RapidAPI-Host": "jsearch.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()

    cutoff = datetime.now(timezone.utc) - timedelta(hours=24)

    jobs = []
    if data.get("status") == "OK":
        for job in data.get("data", []):
            posted = job.get("job_posted_at_datetime_utc")
            if posted:
                posted_dt = datetime.fromisoformat(posted.replace("Z", "+00:00"))
                if posted_dt < cutoff:
                    continue
            jobs.append({
                "title": job.get("job_title", ""),
                "company": job.get("employer_name", ""),
                "location": f"{job.get('job_city', '')}, {job.get('job_country', '')}",
                "description": job.get("job_description", "")[:300],
                "url": job.get("job_apply_link", ""),
                "posted": posted if posted else "unknown"
            })

    print(f"Found {len(jobs)} jobs!")
    return jobs