import requests
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from datetime import datetime
import time

headers = {"User-agent": "crypto-dashboard-script"}
base_url = "https://www.reddit.com/r/CryptoCurrency/new.json"

all_posts = []
after = None
analyzer = SentimentIntensityAnalyzer()

for i in range(5):  # 5 pages × 100 = 500 posts
    params = {"limit": 100}
    if after:
        params["after"] = after

    response = requests.get(base_url, headers=headers, params=params)
    
    if response.status_code != 200:
        print(f"⚠️ Request failed: {response.status_code}")
        break

    data = response.json()["data"]
    posts = data["children"]
    after = data["after"]

    for post in posts:
        post_data = post["data"]
        title = post_data.get("title", "")
        body = post_data.get("selftext", "")
        text = title + " " + body

        if not text.strip():
            continue

        date = datetime.utcfromtimestamp(post_data["created_utc"]).strftime('%Y-%m-%d')
        sentiment = analyzer.polarity_scores(text)
        label = (
            "Positive" if sentiment["compound"] > 0.2 else
            "Negative" if sentiment["compound"] < -0.2 else
            "Neutral"
        )

        all_posts.append({
            "Date": date,
            "Comment": text[:200],
            "Compound Score": sentiment["compound"],
            "Sentiment": label
        })

    if not after:
        break  # No more pages

    time.sleep(1.5)  # Be kind to Reddit's servers

# Save results
if all_posts:
    df = pd.DataFrame(all_posts)
    df.to_csv("reddit_sentiment.csv", index=False)
    print(f"✅ {len(all_posts)} posts saved to reddit_sentiment.csv")
else:
    print("⚠️ No posts found.")
