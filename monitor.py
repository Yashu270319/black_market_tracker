import json
import os

# Thresholds to flag suspicious activity (in %)
SUSPICIOUS_SPREAD_THRESHOLD = {
    "Gold": 3.0,
    "USD": 2.0,
    "Oil": 4.0
}

# Paths
DATA_PATH = os.path.join("data", "prices.json")
BLACKLIST_PATH = os.path.join("data", "blacklist.json")

# Load price data
def load_data():
    with open(DATA_PATH, "r") as f:
        return json.load(f)

# Flag suspicious price spreads
def monitor_prices(data):
    flagged = []
    for entry in data["prices"]:
        commodity = entry["commodity"]
        official = entry["official_price"]
        black = entry["black_market_price"]
        spread_pct = ((black - official) / official) * 100

        if spread_pct > SUSPICIOUS_SPREAD_THRESHOLD[commodity]:
            entry["spread_%"] = round(spread_pct, 2)
            flagged.append(entry)

    return flagged

# Save flagged entries
def save_blacklist(flagged):
    if not flagged:
        return
    with open(BLACKLIST_PATH, "w") as f:
        json.dump(flagged, f, indent=4)

# Print alerts
def print_alerts(flagged, timestamp):
    if not flagged:
        print("[✓] No suspicious activity detected.")
        return

    print(f"\n⚠ Suspicious activity detected at {timestamp}:")
    for item in flagged:
        msg = f"→ {item['region']} | {item['commodity']} | Official: {item['official_price']} | Black: {item['black_market_price']} | Spread: {item['spread_%']}%"
        print(msg)

# Run
if __name__ == "__main__":
    if not os.path.exists(DATA_PATH):
        print("[x] Price data not found. Run generate_data.py first.")
        exit()

    data = load_data()
    flagged = monitor_prices(data)
    print_alerts(flagged, data["timestamp"])
    save_blacklist(flagged)