def get_yield_opportunities(balances, analyst_data=None):

    opportunities = []

    symbols = [
        coin["symbol"]
        for coin in balances
    ]

    if "SUI" in symbols:

        opportunities.append(
            {
                "protocol": "NAVI",
                "strategy": "Liquid staking",
                "apr": 7.2,
                "risk": "Low"
            }
        )

    if "USDC" in symbols or "USDT" in symbols:

        opportunities.append(
            {
                "protocol": "Bucket",
                "strategy": "Stable lending",
                "apr": 11.4,
                "risk": "Low"
            }
        )

    if "HASUI" in symbols:

        opportunities.append(
            {
                "protocol": "Haedal",
                "strategy": "haSUI staking",
                "apr": 8.1,
                "risk": "Low"
            }
        )

    if "WAL" in symbols:

        opportunities.append(
            {
                "protocol": "NAVI",
                "strategy": "Supply WAL",
                "apr": 6.5,
                "risk": "Moderate"
            }
        )

    return opportunities