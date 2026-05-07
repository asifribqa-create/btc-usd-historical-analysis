# BTC USD Historical Data Analysis

A Python-based data visualization and analysis project that analyzes one year of Bitcoin price data and generates 6 key financial charts.

## Technologies Used

- Python
- Pandas
- Matplotlib

## Features

- Data cleaning and preprocessing
- Feature engineering (Moving Averages, Daily Returns, Volatility)
- Portfolio simulation starting from $1000
- 6 automated chart exports

## How To Run

Install dependencies:

```
pip install pandas matplotlib
```

Run the script:

```
python btc_analysis.py
```

## Output Charts

- `graph1_close_price.png` - BTC closing price trend over 1 year
- `graph2_moving_averages.png` - Close price with 7-day and 30-day moving averages
- `graph3_daily_returns.png` - Daily return percentage (green = positive, red = negative)
- `graph4_volume.png` - Trading volume in billion USD
- `graph5_portfolio.png` - Portfolio growth of a $1000 investment
- `graph6_volatility.png` - 7-day rolling volatility

## CSV Format

Input file `BTC_USD_historical_1yr.csv` should have these columns: Date, Open, High, Low, Close, Volume_USD

## Key Metrics Calculated

- Highest and lowest BTC price in the period
- Average closing price
- Best and worst single day returns
- Maximum recorded volatility
- Final portfolio value
