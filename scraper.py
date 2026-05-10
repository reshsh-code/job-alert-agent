import requests
from bs4 import BeautifulSoup

def get_jobs(keyword, location):
    print(f"Searching jobs for: {keyword} in {location}")

    jobs = [
        {
            "title": "AI Engineer",
            "company": "Shopify",
            "location": "Vancouver, BC",
            "description": "Build LLM-powered features, work with Python and APIs",
            "url": "https://shopify.com/careers"
        },
        {
            "title": "Backend Developer",
            "company": "Microsoft",
            "location": "Vancouver, BC",
            "description": "Java and Python backend, no AI experience needed",
            "url": "https://microsoft.com/careers"
        },
        {
            "title": "ML Engineer",
            "company": "Hootsuite",
            "location": "Vancouver, BC",
            "description": "Machine learning models, Python, experience with Claude or OpenAI APIs",
            "url": "https://hootsuite.com/careers"
        },
        {
            "title": "Data Analyst",
            "company": "Slack",
            "location": "Vancouver, BC",
            "description": "SQL and dashboards, no coding required",
            "url": "https://slack.com/careers"
        },
        {
            "title": "Python Developer",
            "company": "Hootsuite",
            "location": "Vancouver, BC",
            "description": "REST APIs, Python, some ML exposure is a plus",
            "url": "https://hootsuite.com/careers"
        },
    ]

    return jobs
