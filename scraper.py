import requests
import json
import time
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin

BASE_URL = "https://quotes.toscrape.com"
HEADERS = {
    "User-Agent": "InternCircle-learning-project (student scraper)"
}


def scrape_quotes():
    url = BASE_URL + "/"
    quotes = []

    print("Starting Web Scraper...\n")

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            quote_blocks = soup.select("div.quote")

            for block in quote_blocks:
                text_element = block.select_one("span.text")
                author_element = block.select_one("small.author")

                if text_element and author_element:
                    quote_data = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in block.select("a.tag")
                        ]
                    }

                    quotes.append(quote_data)

            print("Scraped:", url)

            next_link = soup.select_one("li.next a")

            if next_link:
                url = urljoin(url, next_link["href"])
                time.sleep(1)
            else:
                url = None

        except requests.exceptions.RequestException as error:
            print("Request Error:", error)
            break

    return quotes


def save_json(quotes):
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)

    print("\nQuotes saved to quotes.json")


def save_text(quotes):
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for index, quote in enumerate(quotes, start=1):
            file.write(f"Quote {index}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 60 + "\n")

    print("Quotes saved to quotes.txt")


def display_summary(quotes):
    if not quotes:
        print("\nNo quotes were collected.")
        return

    authors = Counter(
        quote["author"] for quote in quotes
    )

    all_tags = []

    for quote in quotes:
        all_tags.extend(quote["tags"])

    tag_counts = Counter(all_tags)

    print("\n========== SCRAPING SUMMARY ==========")
    print("Total Quotes:", len(quotes))

    print("Most Quoted Author:",
          authors.most_common(1)[0][0])

    if tag_counts:
        print("Most Common Tag:",
              tag_counts.most_common(1)[0][0])
    else:
        print("Most Common Tag: No tags found")

    print("======================================")


def main():
    quotes = scrape_quotes()

    if quotes:
        save_json(quotes)
        save_text(quotes)
        display_summary(quotes)
    else:
        print("Scraping failed. Please try again.")


if __name__ == "__main__":
    main()