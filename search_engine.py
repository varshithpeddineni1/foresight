import requests
from pytrends.request import TrendReq
from newsapi import NewsApiClient
import os
from dotenv import load_dotenv

load_dotenv()

def get_google_trends(keyword, countries):
    pytrends = TrendReq(hl='en-US')
    results = {}
    
    for country in countries:
        try:
            pytrends.build_payload(
                [keyword],
                timeframe='today 3-m',
                geo=country
            )
            data = pytrends.interest_over_time()
            if not data.empty:
                results[country] = int(data[keyword].mean())
            else:
                results[country] = 0
        except:
            results[country] = 0
    
    return results

def get_international_news(keyword):
    newsapi = NewsApiClient(
        api_key=os.getenv('NEWS_API_KEY')
    )
    try:
        articles = newsapi.get_everything(
            q=keyword,
            language='en',
            sort_by='publishedAt',
            page_size=10
        )
        results = []
        for article in articles['articles']:
            results.append({
                'title': article['title'],
                'source': article['source']['name'],
                'description': article['description'],
                'url': article['url'],
                'published': article['publishedAt']
            })
        return results
    except:
        return []

def get_trending_now(country_code):
    pytrends = TrendReq(hl='en-US')
    try:
        trending = pytrends.trending_searches(
            pn=country_code
        )
        return trending[0].tolist()[:10]
    except:
        return []

def calculate_us_gap(trend_data):
    us_score = trend_data.get('US', 0)
    international_scores = [
        v for k, v in trend_data.items()
        if k != 'US'
    ]
    if not international_scores:
        return 0
    avg_international = sum(international_scores) / len(international_scores)
    if avg_international == 0:
        return 0
    gap = ((avg_international - us_score) /
            avg_international) * 100
    return max(0, min(100, int(gap)))