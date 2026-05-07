# ============================================================
# TASK 3: Data Visualization & Analysis (Final Improved Version)
# Tools: Pandas + Matplotlib
# Dataset: BTC_USD_historical_1yr.csv
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# STEP 1: LOAD DATA
# -------------------------------
df = pd.read_csv("BTC_USD_historical_1yr.csv")

print("\nRaw Data:")
print(df.head())

# -------------------------------
# STEP 2: DATA CLEANING
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])

# Sort by date (important for time series)
df = df.sort_values('Date')

# Handle missing values (forward fill)
df.ffill(inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Keep only required columns
df = df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume_USD']]

# Reset index
df.reset_index(drop=True, inplace=True)

print("\nCleaned Data:")
print(df.head())
print(f"\nShape: {df.shape}")

# -------------------------------
# STEP 3: FEATURE ENGINEERING
# -------------------------------
df['Daily_Return'] = df['Close'].pct_change().fillna(0) * 100

# FIX: No NaN in moving averages
df['MA_7']  = df['Close'].rolling(7, min_periods=1).mean()
df['MA_30'] = df['Close'].rolling(30, min_periods=1).mean()

# FIX: No NaN in volatility
df['Volatility'] = df['Daily_Return'].rolling(7).std().fillna(0)

# Portfolio simulation
df['Portfolio_Value'] = 1000 * (df['Close'] / df['Close'].iloc[0])

# -------------------------------
# STEP 4: BASIC ANALYSIS
# -------------------------------
print("\nDescriptive Statistics:")
print(df[['Open', 'High', 'Low', 'Close']].describe())

print("\nKey Metrics:")
print(f"Highest Price : ${df['High'].max():,.2f}")
print(f"Lowest Price  : ${df['Low'].min():,.2f}")
print(f"Average Close : ${df['Close'].mean():,.2f}")
print(f"Best Day      : {df['Daily_Return'].max():.2f}%")
print(f"Worst Day     : {df['Daily_Return'].min():.2f}%")

# -------------------------------
# STEP 5: VISUAL SETTINGS
# -------------------------------
plt.rcParams['figure.figsize'] = (12, 5)
plt.rcParams['font.size'] = 10

def format_plot(title, xlabel, ylabel):
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()

# -------------------------------
# GRAPH 1: CLOSE PRICE
# -------------------------------
plt.figure()
plt.plot(df['Date'], df['Close'], linewidth=1.8)
format_plot("BTC Close Price Trend (1 Year)", "Date", "Price (USD)")
plt.savefig("graph1_close_price.png", dpi=150)
plt.show()

# -------------------------------
# GRAPH 2: MOVING AVERAGES
# -------------------------------
plt.figure()
plt.plot(df['Date'], df['Close'], label='Close', linewidth=1.5)
plt.plot(df['Date'], df['MA_7'], linestyle='--', label='7-Day MA')
plt.plot(df['Date'], df['MA_30'], linestyle='-.', label='30-Day MA')
plt.legend()
format_plot("BTC Trend with 7-Day & 30-Day Moving Averages", "Date", "Price (USD)")
plt.savefig("graph2_moving_averages.png", dpi=150)
plt.show()

# -------------------------------
# GRAPH 3: DAILY RETURNS
# -------------------------------
plt.figure()
colors = ['green' if x >= 0 else 'red' for x in df['Daily_Return']]
plt.bar(df['Date'], df['Daily_Return'], color=colors)
format_plot("Daily Returns (%)", "Date", "Return (%)")
plt.savefig("graph3_daily_returns.png", dpi=150)
plt.show()

# -------------------------------
# GRAPH 4: VOLUME
# -------------------------------
plt.figure()
plt.bar(df['Date'], df['Volume_USD'] / 1e9)
format_plot("Trading Volume (Billion USD)", "Date", "Volume (B USD)")
plt.savefig("graph4_volume.png", dpi=150)
plt.show()

# -------------------------------
# GRAPH 5: PORTFOLIO GROWTH
# -------------------------------
plt.figure()
plt.plot(df['Date'], df['Portfolio_Value'], linewidth=2)

plt.axhline(1000, linestyle='--', label='Initial $1000')

plt.fill_between(df['Date'], df['Portfolio_Value'], 1000,
                 where=df['Portfolio_Value'] >= 1000, alpha=0.2)

plt.fill_between(df['Date'], df['Portfolio_Value'], 1000,
                 where=df['Portfolio_Value'] < 1000, alpha=0.2)

plt.legend()
format_plot("Portfolio Growth ($1000 Investment)", "Date", "Value (USD)")
plt.savefig("graph5_portfolio.png", dpi=150)
plt.show()

# -------------------------------
# GRAPH 6: VOLATILITY
# -------------------------------
plt.figure()
plt.plot(df['Date'], df['Volatility'], linewidth=1.5)
format_plot("7-Day Rolling Volatility", "Date", "Volatility (%)")
plt.savefig("graph6_volatility.png", dpi=150)
plt.show()

# -------------------------------
# FINAL OUTPUT + STRONG INSIGHTS
# -------------------------------
print("\nFinal Portfolio Value:")
print(f"${df['Portfolio_Value'].iloc[-1]:,.2f}")

print("\nInsights:")
print(f"- BTC reached its highest price at ${df['High'].max():,.0f}")
print(f"- Lowest price observed was ${df['Low'].min():,.0f}")
print(f"- Maximum volatility recorded was {df['Volatility'].max():.2f}%")
print("- Short-term trends (MA_7) react faster than long-term trends (MA_30)")
print("- Portfolio growth indicates the profitability of a buy-and-hold strategy")

print("\nDone! All graphs saved successfully.")