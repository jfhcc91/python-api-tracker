import requests
URL = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=eur"

print("--- 🐹 Live Bitcoin Price Tracker ---")
print("Connecting to the network to fetch real-time data...")
try:

    # 1. Ask the web server for the data
    response = requests.get(URL)
        
        # 2. Convert the raw web response into a Python dictionary (JSON data)
    data = response.json()
        
        # 3. Dig deep into the dictionary to grab the exact Euro price
    bitcoinnn_price_eur = data["bitcoin"]["eur"]
        
    print("\n✅ Connection Successful!")
    print(f"Current Bitcoin Price: €{bitcoin_price_eur:,}")
        
        # 4. Logical alert threshold set at €75,000
    if bitcoin_price_eur < 75000:
            print("💡 Alert: Bitcoin is under €75k. Good accumulation zone!")
    else:
        print("🚀 Alert: Bitcoin is riding high above €75k. Trade carefully!")

except Exception as error:
    print(f"\n❌ Something went wrong: {error}")