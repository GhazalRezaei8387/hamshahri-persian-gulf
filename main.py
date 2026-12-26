import time
from src.crawler import collect_news_links
from src.scraper import scrape_article
from src.exporter import export_data


def main():
    print("Starting Hamshahri Persian Gulf scraper...")

    links = collect_news_links()
    print(f"\nCollected {len(links)} news links.")

    articles = []

    for index, url in enumerate(links, start=1):
        try:
            print(f"[{index}/{len(links)}] Scraping: {url}")

            article = scrape_article(url)

            if article["title"] and article["content"]:
                articles.append(article)
            else:
                print("Warning: Article has missing title or content.")

        except Exception as error:
            print(f"Error scraping {url}: {error}")

        time.sleep(1)

    print(f"\nSuccessfully scraped: {len(articles)} articles.")

    export_data(articles)

    print("\nScraping process completed.")


if __name__ == "__main__":
    main()
