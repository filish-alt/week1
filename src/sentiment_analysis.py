import pandas as pd
from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
import matplotlib.pyplot as plt
import seaborn as sns

def get_sentiment_textblob(text):
    return TextBlob(text).sentiment.polarity

def get_sentiment_vader(text):
    analyzer = SentimentIntensityAnalyzer()
    return analyzer.polarity_scores(text)['compound']

def align_and_correlate(news_df, price_df):
    # Normalize dates
    news_df['date'] = pd.to_datetime(news_df['date']).dt.date
    price_df['Date'] = pd.to_datetime(price_df['Date']).dt.date
    
    # Sentiment Analysis
    news_df['sentiment'] = news_df['headline'].apply(get_sentiment_vader)
    
    # Aggregate daily sentiment
    daily_sentiment = news_df.groupby('date')['sentiment'].mean().reset_index()
    daily_sentiment.columns = ['Date', 'Avg_Sentiment']
    
    # Calculate daily returns
    price_df['Return'] = price_df['Close'].pct_change() * 100
    
    # Merge
    merged = pd.merge(daily_sentiment, price_df[['Date', 'Return']], on='Date', how='inner')
    
    return merged

def plot_correlation(df):
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='Avg_Sentiment', y='Return')
    correlation = df['Avg_Sentiment'].corr(df['Return'])
    plt.title(f'Sentiment vs Stock Return (Correlation: {correlation:.2f})')
    plt.xlabel('Average Daily Sentiment')
    plt.ylabel('Daily Return (%)')
    return plt
