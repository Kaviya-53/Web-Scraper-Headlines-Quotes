# Web Scraper for Headlines & Quotes

## Project Overview
This project is a Python-based web scraper that extracts quotes, authors, and tags from a public website using Requests and BeautifulSoup.

## Features
- Extracts quotes from a website.
- Collects author names and tags.
- Scrapes multiple pages automatically.
- Saves extracted data in JSON format.
- Generates a readable text file.
- Displays the total number of quotes.
- Identifies the most quoted author and common tag.
- Handles request errors.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON
- Collections Module

## Data Source
https://quotes.toscrape.com/

This website is designed for practising web scraping.

## Installation

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

## How to Run

Run the following command:

```bash
python scraper.py
```

## Output Files
- `quotes.json` – Stores extracted quotes in JSON format.
- `quotes.txt` – Stores quotes in readable text format.

## Scraping Rules
- Uses a timeout for HTTP requests.
- Includes a descriptive User-Agent.
- Waits one second between page requests.
- Scrapes only the public practice website.

## Author
Kaviya G