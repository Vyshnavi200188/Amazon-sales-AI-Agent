import requests
from bs4 import BeautifulSoup
import time
import os

urls = [
    "https://www.aboutamazon.com/about-us",
    "https://www.aboutamazon.com/our-leadership",
    "https://www.aboutamazon.com/our-business",
    "https://www.aboutamazon.com/news",
]

def scrape_pages(url_list):
    all_text = []
    headers = {"User-Agent": "Mozilla/5.0"}
    for url in url_list:
        print(f"Scraping {url}")
        resp = requests.get(url, headers=headers)
        soup = BeautifulSoup(resp.text, "html.parser")
        paragraphs = soup.find_all(["p", "h1", "h2", "h3"])
        page_text = "\n".join(p.get_text(strip=True) for p in paragraphs)
        all_text.append(page_text)
        time.sleep(1)
    return "\n\n".join(all_text)

os.makedirs("data", exist_ok=True)
corpus = scrape_pages(urls)

with open("data/amazon_corpus.txt", "w", encoding="utf-8") as f:
    f.write(corpus)

print("✅ Amazon corpus saved")
