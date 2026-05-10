import anthropic
import os
from dotenv import load_dotenv
from scraper import get_jobs

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def filter_jobs_with_claude(jobs, user_preferences):
    print("Claude is analyzing jobs...")

    jobs_text = ""
    for i, job in enumerate(jobs):
        jobs_text += f"Job {i+1}:\n- Title: {job['title']}\n- Company: {job['company']}\n- Location: {job['location']}\n- Description: {job['description']}\n\n"

    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": (
                    "You are a job search assistant.\n\n"
                    f"User preferences: {user_preferences}\n\n"
                    f"Here are the available jobs:\n{jobs_text}\n"
                    "Analyze each job and:\n"
                    "1. Give it a match score out of 10\n"
                    "2. Say why it matches or does not match\n"
                    "3. Recommend the top 2 jobs\n\n"
                    "Be concise and helpful."
                )
            }
        ]
    )

    return response.content[0].text

def run_agent():
    print("=== Job Alert Agent ===\n")

    keyword = input("What kind of job are you looking for? ")
    location = input("Where? ")
    preferences = input("Any preferences? (e.g. Python, AI, remote, junior): ")

    jobs = get_jobs(keyword, location)
    print(f"\nFound {len(jobs)} jobs. Sending to Claude...\n")

    result = filter_jobs_with_claude(jobs, preferences)

    print("=== Claude's Recommendations ===\n")
    print(result)

if __name__ == "__main__":
    run_agent()
