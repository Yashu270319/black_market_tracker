import streamlit as st
import json
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt
import seaborn as sns

# Paths
DATA_PATH = os.path.join("data", "prices.json")
BLACKLIST_PATH = os.path.join("data", "blacklist.json")

# Load Data
@st.cache_data
def load_data():
    with open(DATA_PATH, "r") as f:
        raw = json.load(f)
    df = pd.DataFrame(raw["prices"])
    df["timestamp"] = raw["timestamp"]
    df["spread_%"] = ((df["black_market_price"] - df["official_price"]) / df["official_price"]) * 100
    return df, raw["timestamp"]

# Load Blacklist
@st.cache_data
def load_blacklist():
    if not os.path.exists(BLACKLIST_PATH):
        return pd.DataFrame()
    with open(BLACKLIST_PATH, "r") as f:
        data = json.load(f)
    return pd.DataFrame(data)

# Main App
st.set_page_config(page_title="Black Market Price Tracker", layout="wide")
st.title("Black Market Price Tracker")
st.caption("Tracking unofficial price spikes in gold, oil, and USD across key regions.")
st.markdown("---")

# Load and display
df, timestamp = load_data()
blacklist_df = load_blacklist()

# Last updated
st.markdown(f"Last Updated: {timestamp}")

# Price Comparison Table
st.subheader("Official vs Black Market Prices")
st.dataframe(df[["region", "commodity", "official_price", "black_market_price", "spread_%"]], use_container_width=True)


st.subheader("Advanced Visualization")

# Heatmap
st.markdown("###Spread % Heatmap")

heatmap_data = df.pivot_table(values="spread_%", index="region", columns="commodity")

fig1, ax1 = plt.subplots(figsize=(8, 4))
sns.heatmap(heatmap_data, annot=True, cmap="coolwarm", center=0, ax=ax1)
st.pyplot(fig1)

# --- Boxplot: Spread Distribution per Commodity ---
st.markdown("###Spread % Distribution per Commodity")

fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.boxplot(data=df, x="commodity", y="spread_%", palette="Set2", ax=ax2)
st.pyplot(fig2)


# Visual Spread Analysis
st.subheader("Price Spread % by Region and Commodity")
chart_data = df.copy()
chart_data["label"] = chart_data["region"] + " | " + chart_data["commodity"]
chart_data = chart_data.sort_values(by="spread_%", ascending=False)

st.bar_chart(chart_data.set_index("label")["spread_%"])

# Alerts
st.subheader("Flagged Suspicious Entries")
if not blacklist_df.empty:
    st.dataframe(blacklist_df[["region", "commodity", "official_price", "black_market_price", "spread_%"]], use_container_width=True)
    st.warning("Suspicious activity detected in the above entries.")
else:
    st.success("No suspicious activity detected in latest data.")

# Footer
st.markdown("...")
