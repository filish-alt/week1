import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_mock_financial_news(n=1000):
    headlines = [
        "FDA approval for new drug",
        "Price target raised by analysts",
        "Earnings beat expectations",
        "Stock price plunges after scandal",
        "New CEO appointed for major tech firm",
        "Market rallies on positive economic data",
        "Company announces massive layoff",
        "Merger and acquisition news",
        "Dividend increase announced",
        "Quarterly results show growth"
    ]
    
    publishers = [
        "Benzinga",
        "Reuters",
        "Bloomberg",
        "CNBC",
        "Wall Street Journal",
        "user1@company.com",
        "user2@org.org",
        "FinViz"
    ]
    
    data = {
        'headline': [np.random.choice(headlines) + f" {i}" for i in range(n)],
        'publisher': [np.random.choice(publishers) for _ in range(n)],
        'date': [(datetime(2023, 1, 1) + timedelta(days=np.random.randint(0, 365))).strftime('%Y-%m-%d %H:%M:%S') for _ in range(n)],
        'stock': [np.random.choice(['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA']) for _ in range(n)]
    }
    
    df = pd.DataFrame(data)
    df.to_csv('data/raw_analyst_ratings.csv', index=False)
    print("Mock data generated at data/raw_analyst_ratings.csv")

def generate_mock_stock_prices(symbol='AAPL', n=1000):
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=i) for i in range(n)]
    
    # Filter for weekdays only (approximate)
    trading_dates = [d for d in dates if d.weekday() < 5]
    n_trading = len(trading_dates)
    
    close_prices = 150 + np.cumsum(np.random.normal(0, 2, n_trading))
    data = {
        'Date': trading_dates,
        'Open': close_prices * (1 + np.random.normal(0, 0.01, n_trading)),
        'High': close_prices * (1 + np.abs(np.random.normal(0, 0.02, n_trading))),
        'Low': close_prices * (1 - np.abs(np.random.normal(0, 0.02, n_trading))),
        'Close': close_prices,
        'Volume': np.random.randint(1000000, 5000000, n_trading)
    }
    
    df = pd.DataFrame(data)
    df.to_csv(f'data/{symbol}_historical.csv', index=False)
    print(f"Mock stock prices generated at data/{symbol}_historical.csv")

if __name__ == "__main__":
    import os
    os.makedirs('data', exist_ok=True)
    generate_mock_financial_news()
    generate_mock_stock_prices('AAPL')
    generate_mock_stock_prices('MSFT')
    generate_mock_stock_prices('GOOGL')
