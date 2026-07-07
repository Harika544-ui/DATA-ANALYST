from textblob import TextBlob
import pandas as pd

# Sample reviews
reviews = [
    "This product is amazing!",
    "I love this phone.",
    "The service was excellent.",
    "The quality is very bad.",
    "I hate this product.",
    "It is okay, nothing special."
]

results = []

for review in reviews:
    analysis = TextBlob(review)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    results.append([review, sentiment])

df = pd.DataFrame(results, columns=["Review", "Sentiment"])

print(df)

df.to_csv("sentiment_results.csv", index=False)

print("\nTask 4 Completed Successfully")