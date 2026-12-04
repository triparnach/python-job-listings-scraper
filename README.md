# Python Job Listings Scraper

A beginner Python project that collects listings from the Fake Python Jobs practice site using Requests and Beautiful Soup, then saves them to a CSV file.

Project URL: https://roadmap.sh/projects/job-listings-scraper

## Fields collected

- `title`
- `company`
- `location`
- `job_detail_url`

If a field is missing from a listing, the scraper writes a blank value for it.

## Requirements

- Python 3.11 or newer
- Dependencies listed in `requirements.txt`

## Setup on Windows PowerShell

From this project folder, create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
python scraper.py
```

The script creates or replaces `jobs.csv` in this folder. It prints the number of listings extracted and saved.

## Data source

https://realpython.github.io/fake-jobs/
