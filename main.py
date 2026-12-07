import feedparser
from datetime import datetime

# Fashion industry news sources
RSS_FEEDS = {
    "Business of Fashion": "https://www.businessoffashion.com/feed/",
    "Vogue Business": "https://www.voguebusiness.com/feed",
}

def collect_news():
    articles = []

    for source, url in RSS_FEEDS.items():
        feed = feedparser.parse(url)

        for entry in feed.entries[:10]:
            articles.append({
                "source": source,
                "title": entry.get("title", ""),
                "link": entry.get("link", ""),
                "published": entry.get("published", "N/A")
            })

    return articles


def generate_report(articles):
    today = datetime.now().strftime("%Y-%m-%d")

    with open("weekly_report.md", "w", encoding="utf-8") as file:
        file.write(f"# Fashion Industry Weekly Report\n")
        file.write(f"Date: {today}\n\n")

        for article in articles:
            file.write(f"## {article['title']}\n")
            file.write(f"- Source: {article['source']}\n")
            file.write(f"- Published: {article['published']}\n")
            file.write(f"- Link: {article['link']}\n\n")


if __name__ == "__main__":
    news = collect_news()
    generate_report(news)
    print(f"Collected {len(news)} articles.")
