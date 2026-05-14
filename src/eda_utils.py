import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
import nltk

def load_data(filepath):
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    return df

def get_headline_stats(df):
    df['headline_len'] = df['headline'].apply(len)
    return df['headline_len'].describe()

def get_publisher_counts(df):
    # Extract domain if email
    df['publisher_clean'] = df['publisher'].apply(lambda x: x.split('@')[-1] if '@' in str(x) else x)
    return df['publisher_clean'].value_counts()

def plot_publication_trends(df):
    df['date_only'] = df['date'].dt.date
    trends = df.groupby('date_only').size()
    plt.figure(figsize=(12, 6))
    trends.plot(kind='line')
    plt.title('Publication Trends Over Time')
    plt.xlabel('Date')
    plt.ylabel('Number of Articles')
    plt.grid(True)
    return plt

def perform_text_analysis(df, column='headline', n_features=20):
    nltk.download('stopwords', quiet=True)
    nltk.download('punkt', quiet=True)
    stop_words = set(stopwords.words('english'))
    
    # Simple TF-IDF
    tfidf = TfidfVectorizer(stop_words='english', max_features=n_features)
    tfidf_matrix = tfidf.fit_transform(df[column])
    feature_names = tfidf.get_feature_names_out()
    
    return feature_names
