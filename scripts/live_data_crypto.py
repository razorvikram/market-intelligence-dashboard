import requests
import pandas as pd
from datetime import datetime

API_KEY = "N33THT1R5K5HDGE4"
symbols = ['AAVE','BNB','BTC','ADA','LINK','ATOM','CRO','DOGE','EOS','ETH','MIOTA','LTC','XMR','XEM','DOT','SOL','XLM','USDT','TRX','UNI','USDC','WBTC','XRP']
market = "USD"

all_data = []

for symbol in symbols:
    print(f"📡 Fetching {symbol}...")
    url = f"https://www.alphavantage.co/query?function=DIGITAL_CURRENCY_DAILY&symbol={symbol}&market={market}&apikey={API_KEY}"
    r = requests.get(url)

    if r.status_code != 200:
        print(f"❌ API error for {symbol}: {r.status_code}")
        continue

    data = r.json()
    daily_key = "Time Series (Digital Currency Daily)"

    if daily_key not in data:
        print(f"❌ No data returned for {symbol}. Response: {data}")
        continue

    for date_str, daily_values in data[daily_key].items():
        try:
            date_obj = datetime.strptime(date_str, "%Y-%m-%d")

            open_price = float(daily_values.get("1a. open (USD)", daily_values.get("1. open", 0)))
            high_price = float(daily_values.get("2a. high (USD)", daily_values.get("2. high", 0)))
            low_price = float(daily_values.get("3a. low (USD)", daily_values.get("3. low", 0)))
            close_price = float(daily_values.get("4a. close (USD)", daily_values.get("4. close", 0)))
            volume = float(daily_values["5. volume"])

            marketcap = close_price * volume

            # ⛔ Remove rows where both high and low are zero or missing, OR marketcap is 0
            if ((high_price == 0 and low_price == 0) or marketcap == 0):
                continue

            all_data.append({
                "Symbol": symbol,
                "Date/Time": date_obj,
                "High": high_price,
                "Low": low_price,
                "Open": open_price,
                "Close": close_price,
                "Volume": volume,
                "Marketcap": marketcap
            })

        except Exception as e:
            print(f"⚠️ Skipping {symbol} {date_str}: {e}")
            continue

# Convert to DataFrame
df = pd.DataFrame(all_data)

# Sort and save
df.sort_values(by=["Symbol", "Date/Time"], inplace=True)
df.to_csv("live_crypto_data.csv", index=False)
print("📁 File saved: cleaned_crypto_data.csv")
