# Back-end for custom
# news aggregator

import feedparser
from flask import Flask, render_template, request


app = Flask(__name__)

RSS_FEEDS = {
    'Yahoo Finance': 'https://finance.yahoo.com/news/rssindex',
    'Hacker news': 'https://news.ycombinator.com/rss',
    'Wall Street Journal': 'https://feeds.a.dj.com/rss/RSSMarketsMain.xml',
    'CNBC': 'https://search.cnbc.com/rs/search/combinedcmd/view.xml?partnerId=wrss01&id=15839069'
}


@app.route('/')
def index():

    # collect the articles
    articles = []

    # iterate over feeds and store parsed feed
    for source, feed in RSS_FEEDS.items():
        parsed_feed = feedparser.parse(feed)
        entries = [(source, entry) for entry in parsed_feed.entries]

        # append entries to articles
        articles.extend(entries)

    # sort by publish date, reverse for newest article first
    articles = sorted(articles, key=lambda x: x[1].published_parsed, reverse=True)

    # sets page default to 1
    page = request.args.get('page', 1, type=int)
    # articles per page
    per_page = 10
    total_articles = len(articles)

    # start point index 0
    start = (page-1) * per_page
    # slice boundary
    end = start + per_page

    # new list containing items for current page
    paginated_articles = articles[start:end]

    # returns all of the articles
    return render_template('index.html', articles=paginated_articles, page=page, total_pages = total_articles // per_page + 1)


@app.route('/search')
def search():
    query = request.args.get('q')

    articles = []
    for source, feed in RSS_FEEDS.items():
        parsed_feed = feedparser.parse(feed)
        entries = [(source, entry) for entry in parsed_feed.entries]
        articles.extend(entries)

    # keep case insensitive, if article in query store in results
    results = [article for article in article if query.lower() in article[1].title.lower()]

    return render_template('search_results.html', articles=results, query=query)

if __name__ == '__main__':
    app.run(debug=True)
