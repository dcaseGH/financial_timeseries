import yfinance as yf

print("Downloading FTSE 100 data...")
# Ticker for FTSE 100 is ^FTSE
ticker = "^FTSE"
start_date = '1990-01-01'
end_date = '2026-01-01'

# Download historical data (Daily)
# Options for period: 1d, 5d, 1mo, 1y, 5y, max
# Options for interval: 1m (last 7 days), 1h, 1d, 1wk
data = yf.download(ticker, start=start_date, end=end_date, interval="1d")

# Save to CSV
data.to_csv(f"ftse100_{start_date}_{end_date}.csv")
print(data.head())