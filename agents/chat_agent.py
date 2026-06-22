import os
import requests
from dotenv import load_dotenv
from yield_pkg.opportunities import get_yield_opportunities

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

# Use whichever free model you're currently using
MODEL = "openrouter/free"


def ask_treasury(
        portfolio,
        question,
        history,
        previous_report="",
        balances=None,
        yield_data=None,
        rebalance_plan=None
):
    rebalance_text = ""

    if rebalance_plan:

        rebalance_text = "\nSuggested Rebalance:\n"

        for item in rebalance_plan:
            rebalance_text += (
                f"{item['action']} "
                f"{item['amount']}% "
                f"{item['token']}\n"
            )


    # -------------------------
    # Yield opportunities
    # -------------------------
    if yield_data is None:
        yield_data = get_yield_opportunities(balances)

    yield_text = ""

    holdings_text = ""

    if balances:

        for coin in balances:
            holdings_text += (
                f"{coin['amount']} "
                f"{coin['symbol']}\n"
            )

    for item in (yield_data or []):
        protocol = item.get("protocol", "Unknown")
        strategy = item.get("strategy", "")
        apr = item.get("apr", "")
        risk = item.get("risk", "")

        yield_text += (
            f"{protocol} | "
            f"{strategy} | "
            f"{apr}% APR | "
            f"Risk: {risk}\n"
        )

    {
        "role": "user",
        "content":
            f"Portfolio:\n{portfolio}\n"
            f"{yield_text}\n"
            f"{rebalance_text}"
    }

    # -------------------------
    # Base messages
    # -------------------------
    messages = [
        {
            "role": "system",
            "content": """
You are TreasuryOS, an AI financial copilot for Sui users.

Rules:

- Maximum 120 words.
- Never mention knowledge cutoffs.
- Never mention being an AI.
- Never mention dates unless supplied by the user.
- Use markdown.
- Focus on portfolio allocation, diversification, risk, valuation and yield opportunities.
- Assume the Portfolio Summary is accurate.
- Use supplied risk scores.
- Use supplied diversification scores.
- Avoid recalculating percentages.
- Give concise actionable recommendations.
- Never invent token amounts.
- Never estimate holdings not explicitly provided.
- Use only the exact portfolio values supplied.
- If amounts are unavailable, speak generally.
- Recommend only Sui-native protocols.
- Never suggest Ethereum, Solana or other chains.
- Never mention protocols outside Sui.
- Use only supplied wallet holdings.
- If the wallet is mostly stablecoins, recognize this as defensive positioning.
- Treat stablecoin concentration as safe capital waiting for opportunities.
- Recommend yield strategies only for assets actually owned.
- Never invent holdings.

Always answer in this format:

## Assessment
One or two concise sentences.

## Recommendation
- Bullet point
- Bullet point
- Bullet point

## Risk
Low / Moderate / High
"""
        },

        {
            "role": "user",
            "content":
                f"""
        Wallet Holdings

        {holdings_text}
        
        Portfolio Summary
        
        {portfolio}

        Current Yield Opportunities

        {yield_text}

        Suggested Rebalance

        {rebalance_text}
        """
        }
    ]

    # -------------------------
    # Previous report context
    # -------------------------
    if previous_report:

        messages.append(
            {
                "role": "system",
                "content":
f"""
Previous Report

{previous_report}

Compare against this report when relevant.
Highlight changes and suggest improvements.
"""
            }
        )

    # -------------------------
    # Previous conversation
    # -------------------------
    messages.extend(history)

    # -------------------------
    # Current question
    # -------------------------
    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    # -------------------------
    # OpenRouter request
    # -------------------------
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": messages,
            "temperature": 0.3
        }
    )

    result = response.json()


    # Error handling
    if "choices" not in result:
        print(result)

        if "error" in result:
            return f"API Error:\n\n{result['error']}"

        return f"Unexpected response:\n\n{result}"

    return result["choices"][0]["message"]["content"]