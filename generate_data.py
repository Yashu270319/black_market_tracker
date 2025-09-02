import json
import os
import random
from datetime import datetime

# Regions and Commodities
regions = ["Delhi", "Karachi", "Dubai", "Istanbul"]
commodities = ["Gold", "USD", "Oil"]

# Base Prices (official)
base_prices = {
    "Gold": 6000,    # per gram in INR
    "USD": 83,       # 1 USD in INR
    "Oil": 85        # per barrel in USD
}

# Output file path
output_path = os.path.join("data", "prices.json")

# Helper: generate slight random fluctuation
def fluctuate(price, is_black=False):
    fluctuation = random.uniform(-1, 1) if not is_black else random.uniform(-5, 8)
    return round(price + (price * fluctuation / 100), 2)

# Build data
def generate_data():
    data = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "prices": []
    }

    for region in regions:
        for commodity in commodities:
            official = fluctuate(base_prices[commodity])
            black = fluctuate(official, is_black=True)

            data["prices"].append({
                "region": region,
                "commodity": commodity,
                "official_price": official,
                "black_market_price": black
            })

    return data

# Save to JSON
def save_data(data):
    with open(output_path, "w") as f:
        json.dump(data, f, indent=4)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    data = generate_data()
    save_data(data)
    print(f"Data generated and saved to {output_path}")