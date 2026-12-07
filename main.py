
import feedparser
import urllib.request
from datetime import datetime
from urllib.parse import quote

# Google News RSS: fashion and luxury industry
SEARCH_TOPICS = [
    "luxury fashion industry",
    "fashion retail sales",
    "luxury brand business",
    "fashion consumer trends",
    "global luxury market"
]

def collect_news():
    articles = []

    for topic in SEARCH_TOPICS:
        url = (
            "https://news.google.com/rss/search?q="
            + quote(topic)
            + "&hl=en-US&gl=US&ceid=US:en"
        )

        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0"}
            )

            response = urllib.request.urlopen(request, timeout=20)
            feed = feedparser.parse(response.read())

            for entry in feed.entries[:5]:
                articles.append({
                    "source": topic,
                    "title": entry.get("title", ""),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", "N/A")
                })

        except Exception as error:
            print(f"Error collecting {topic}: {error}")

    # Remove duplicate articles
    unique_articles = {}
    for article in articles:
        if article["link"]:
            unique_articles[article["link"]] = article

    return list(unique_articles.values())


def generate_report(articles):
    today = datetime.now().strftime("%Y-%m-%d")

    with open("weekly_report.md", "w", encoding="utf-8") as file:
        file.write("# Fashion Industry Weekly Report\n\n")
        file.write(f"Date: {today}\n\n")
        file.write(f"Total articles collected: {len(articles)}\n\n")

        for article in articles:
            file.write(f"## {article['title']}\n")
            file.write(f"- Topic: {article['source']}\n")
            file.write(f"- Published: {article['published']}\n")
            file.write(f"- Link: {article['link']}\n\n")

    print(f"Collected {len(articles)} articles.")


if __name__ == "__main__":
    news = collect_news()
    generate_report(news)
