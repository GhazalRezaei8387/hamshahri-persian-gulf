import requests
from bs4 import BeautifulSoup


HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
}


def scrape_article(url):
    response = requests.get(url, headers=HEADERS, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    article = soup.select_one("article")

    if not article:
        raise ValueError(f"Article not found: {url}")

    # عنوان
    title_tag = article.select_one(".item-title h1") or article.find("h1")
    title = title_tag.get_text(" ", strip=True) if title_tag else None

    # متن خبر: لید + متن اصلی
    content_parts = []

    intro = article.select_one("p.introtext")
    if intro:
        content_parts.append(intro.get_text(" ", strip=True))

    content_container = article.select_one(".item-body .item-text")
    if content_container:
        for p in content_container.find_all("p"):
            text = p.get_text(" ", strip=True)
            if text:
                content_parts.append(text)

    # حذف پاراگراف‌های تکراری
    content = "\n".join(dict.fromkeys(content_parts)) or None

    # برچسب‌ها
    tags = []
    tag_section = article.select_one("section.tags")

    if tag_section:
        tags = [
            tag.get_text(" ", strip=True)
            for tag in tag_section.select('a[href*="/tag/"]')
            if tag.get_text(" ", strip=True)
        ]

    # تاریخ انتشار
    date_tag = article.select_one(".item-date > span")
    published_at = date_tag.get_text(" ", strip=True) if date_tag else None

    if not published_at:
        date_meta = soup.find(
            "meta",
            attrs={"name": "nastooh:publishDate"}
        )
        if date_meta:
            published_at = date_meta.get("content")

    return {
        "title": title,
        "content": content,
        "tags": tags,
        "published_at": published_at,
        "url": url
    }
