import requests
from bs4 import BeautifulSoup
import re
import time

BASE_URL = "https://www.hamshahrionline.ir"
CATEGORY_ID = 57
TARGET_COUNT = 451

HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}


def get_archive_url(page):
    if page == 1:
        return f"{BASE_URL}/archive?tp={CATEGORY_ID}"

    return (
        f"{BASE_URL}/page/archive.xhtml"
        f"?wide=0&ms=0&pi={page}&tp={CATEGORY_ID}"
    )


def get_news_links(page):
    url = get_archive_url(page)

    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    news_ids = []

    for link in soup.select('a[href*="/news/"]'):
        match = re.search(r"/news/(\d+)", link.get("href", ""))

        if not match:
            continue

        news_id = match.group(1)

        if news_id in {"531930", "422003"}:
            continue

        if news_id not in news_ids:
            news_ids.append(news_id)

    return [
        f"{BASE_URL}/news/{news_id}"
        for news_id in news_ids
    ]


def collect_news_links(target_count=TARGET_COUNT):
    all_links = []
    seen_ids = set()
    page = 1

    while len(all_links) < target_count:
        print(f"Reading archive page {page}...")

        try:
            links = get_news_links(page)
        except requests.RequestException as error:
            print(f"Error on page {page}: {error}")
            break

        if not links:
            print("No more news found.")
            break

        new_count = 0

        for link in links:
            news_id = link.rstrip("/").split("/")[-1]

            if news_id not in seen_ids:
                seen_ids.add(news_id)
                all_links.append(link)
                new_count += 1

                if len(all_links) >= target_count:
                    break

        print(f"New news: {new_count} | Total: {len(all_links)}")

        if new_count == 0:
            print("No new news on this page.")
            break

        page += 1
        time.sleep(1)

    return all_links
