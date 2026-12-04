import csv
import requests
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"
CSV_FILE = "jobs.csv"
FIELDNAMES = ["title", "company", "location", "job_detail_url"]

response = requests.get(URL, timeout=20)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
results = soup.find(id="ResultsContainer")

if results is None:
    print("Could not find the job listings container.")
else:
    job_cards = results.find_all("div", class_="card-content")
    jobs = []

    for job_card in job_cards:
        title_element = job_card.find("h2", class_="title")
        company_element = job_card.find("h3", class_="company")
        location_element = job_card.find("p", class_="location")
        links = job_card.find_all("a")

        job = {
            "title": title_element.get_text(strip=True) if title_element else "",
            "company": company_element.get_text(strip=True) if company_element else "",
            "location": location_element.get_text(strip=True) if location_element else "",
            "job_detail_url": links[1].get("href", "") if len(links) > 1 else "",
        }
        jobs.append(job)

    print(f"Extracted {len(jobs)} jobs.")

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(jobs)

    print(f"Saved {len(jobs)} jobs to {CSV_FILE}.")