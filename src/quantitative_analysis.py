import pandas as pd
import talib
import pynance as pn
import matplotlib.pyplot as plt

def compute_technical_indicators(df):
    # Ensure columns are correctly typed
    df['Close'] = pd.to_numeric(df['Close'])
    df['High'] = pd.to_numeric(df['High'])
    df['Low'] = pd.to_numeric(df['Low'])
    df['Open'] = pd.to_numeric(df['Open'])
    df['Volume'] = pd.to_numeric(df['Volume'])
    
    # Simple Moving Average
    df['SMA_20'] = talib.SMA(df['Close'], timeperiod=20)
    df['SMA_50'] = talib.SMA(df['Close'], timeperiod=50)
    
    # Exponential Moving Average
    df['EMA_20'] = talib.EMA(df['Close'], timeperiod=20)
    
    # Relative Strength Index
    df['RSI'] = talib.RSI(df['Close'], timeperiod=14)
    
    # MACD
    df['MACD'], df['MACD_signal'], df['MACD_hist'] = talib.MACD(df['Close'], fastperiod=12, slowperiod=26, signalperiod=9)
    
    return df

def plot_indicators(df, symbol):
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(14, 12), sharex=True)
    
    # Price and MA
    ax1.plot(df.index, df['Close'], label='Close Price', alpha=0.5)
    ax1.plot(df.index, df['SMA_20'], label='SMA 20')
    ax1.plot(df.index, df['SMA_50'], label='SMA 50')
    ax1.set_title(f'{symbol} Price and Moving Averages')
    ax1.legend()
    
    # RSI
    ax2.plot(df.index, df['RSI'], label='RSI', color='purple')
    ax2.axhline(70, linestyle='--', color='red', alpha=0.5)
    ax2.axhline(30, linestyle='--', color='green', alpha=0.5)
    ax2.set_title('Relative Strength Index (RSI)')
    ax2.legend()
    
    # MACD
    ax3.plot(df.index, df['MACD'], label='MACD', color='blue')
    ax3.plot(df.index, df['MACD_signal'], label='Signal', color='red')
    ax3.bar(df.index, df['MACD_hist'], label='Hist', color='gray', alpha=0.3)
    ax3.set_title('MACD')
    ax3.legend()
    
    plt.tight_layout()
    return fig
