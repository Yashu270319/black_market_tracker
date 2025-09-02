#  Black Market Price Tracker

A simulated data project that mimics the behavior of black market pricing in contrast to official rates — designed by a self-taught Python developer to explore automation, data analysis, and visualization with a real-world edge.

---

## Overview

This project generates fake financial transaction data for key commodities like Gold, USD, and Crude Oil, across high-risk regions such as Delhi, Karachi, Dubai, and Istanbul.  
It compares official vs black market prices, flags suspicious spreads, and visually presents insights using Streamlit, Seaborn, and Matplotlib.

>  Inspired by anti-money laundering (AML) systems and real-time financial surveillance tools used by banks and regulatory bodies — but with a creative twist.

---

##  Features

-  Auto-generates realistic price data (daily/hourly simulation)
-  Calculates spread % between black market and official rates
-  Flags regions & commodities exceeding suspicious thresholds
-  Interactive Streamlit dashboard with:
  - Live price comparison tables
  - Spread bar charts
  - Heatmaps and boxplots using Seaborn & Matplotlib
-  Saves suspicious entries to a blacklist (data/blacklist.json)
-  Clean, modular code structure with reusable utils

---