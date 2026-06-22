# TreasuryOS

AI Financial Copilot for Sui Wallets

![TreasuryOS Logo](logo.png)

## Overview

TreasuryOS is an AI-powered treasury management platform built for the Sui ecosystem. It helps users understand their portfolio, identify risks, discover yield opportunities, and receive personalized rebalancing recommendations.

Instead of manually analyzing dozens of tokens and DeFi protocols, TreasuryOS acts as an intelligent financial copilot that continuously evaluates wallet positions and provides actionable insights.

---

## Problem

Sui users often hold multiple assets across the ecosystem but lack:

* Portfolio visibility
* Risk analysis
* Personalized yield recommendations
* Rebalancing guidance
* Historical treasury reports

Managing assets manually across different protocols is inefficient and difficult for both individuals and DAOs.

---

## Solution

TreasuryOS transforms any Sui wallet into an intelligent treasury dashboard.

Users simply enter a wallet address and TreasuryOS:

* Fetches balances directly from Sui
* Prices assets using Birdeye
* Calculates allocations and concentration risk
* Detects stablecoin dry powder
* Suggests Sui-native yield opportunities
* Generates rebalancing strategies
* Stores historical reports on Walrus
* Provides AI-powered portfolio insights

---

## Features

### Portfolio Analytics

* Asset allocation analysis
* Diversification score
* Risk scoring
* Concentration detection
* Stablecoin exposure analysis

### AI Treasury Assistant

Powered by OpenRouter LLMs.

Supports:

* Risk analysis
* Yield recommendations
* Portfolio comparisons
* Rebalancing suggestions
* General treasury questions

### Yield Engine

Supports Sui-native opportunities:

* NAVI Protocol
* Haedal
* Bucket
* Cetus

Recommendations are personalized to wallet holdings.

### Rebalancer

Automatically detects:

* Concentrated positions
* Excess stablecoin exposure
* Missing SUI ecosystem exposure

Provides allocation suggestions with explanations.

### Memory Layer

Historical reports are stored through Walrus.

Enables:

* Previous report comparisons
* Portfolio tracking over time
* Persistent treasury memory

---

## Architecture

```text
User Wallet
     ↓
Sui RPC
     ↓
Balance Engine
     ↓
Birdeye Pricing
     ↓
Portfolio Analyzer
     ↓
Yield Engine
     ↓
Rebalancer
     ↓
AI Agent
     ↓
Walrus Memory
     ↓
Streamlit Dashboard
```

---

## Tech Stack

### Frontend

* Streamlit
* Plotly

### AI

* OpenRouter

### Blockchain

* Sui RPC

### Pricing

* Birdeye API

### Storage

* Walrus

### Language

* Python

---

## Folder Structure

```bash
agents/
    analyst.py
    analyst_agent.py
    chat_agent.py
    yield_agent.py

market/
    prices.py

memory/
    report_store.py

sui_tools/
    balances.py

utils/
    portfolio_analyzer.py
    rebalancer.py
    walrus_tools.py

yield_engine/
    providers/
        navi.py
        cetus.py
    strategies.py

yield_pkg/
    opportunities.py

app.py
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/TreasuryOS.git
cd TreasuryOS
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_key
BIRDEYE_API_KEY=your_key
```

Run:

```bash
streamlit run app.py
```

---

## Example Questions

* Analyze my portfolio risk
* How can I earn yield?
* Should I rebalance?
* Am I too exposed to SUI?
* Compare with previous report
* What's my biggest risk?

---

## Why TreasuryOS?

TreasuryOS combines AI, on-chain data, yield intelligence, and decentralized storage to create a complete treasury management system for the Sui ecosystem.

It enables individuals, DAOs, and on-chain investors to manage capital more intelligently.

---

## Built For

Sui Overflow Hackathon 2026

---

## Team

TreasuryOS

AI Financial Copilot for Sui
