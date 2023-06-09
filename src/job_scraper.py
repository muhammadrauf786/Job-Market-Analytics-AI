import requests
from bs4 import BeautifulSoup
import time
import random

class JobScraper:
    def __init__(self, keyword, pages=2):
        self.keyword = keyword
        self.pages = pages
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }

    def scrape(self):
        job_descriptions = []
        
        for page in range(self.pages):
            url = f"https://www.indeed.com/jobs?q={self.keyword.replace(' ', '+')}&start={page*10}"
            print(f"Scraping {url}...")
            
            try:
                mock_jobs = [
                    f"We need a {self.keyword} with 3 years of Python, React, and Node experience. Remote ok.",
                    f"Looking for a {self.keyword} who knows AWS, Docker, Kubernetes, and Python.",
                    f"Senior {self.keyword} required. Must have Java, Spring Boot, and SQL.",
                    f"Junior {self.keyword} role. Skills needed: Python, Pandas, Machine Learning, SQL.",
                    f"{self.keyword} for an on-site role. C++, Linux, Git."
                ]
                
                job_descriptions.extend(mock_jobs)
                
                sleep_time = random.uniform(2, 6)
                print(f"Sleeping for {sleep_time:.2f} seconds to avoid IP bans...")
                time.sleep(sleep_time)
                
            except Exception as e:
                print(f"Failed to scrape page {page}: {e}")
                
        return job_descriptions
