def generate_yield_plan(balances):

    opportunities = []

    if not balances:
        return opportunities

    symbols = [
        coin["symbol"]
        for coin in balances
    ]

    # SUI holder
    if "SUI" in symbols:

        opportunities.append(
            {
                "protocol": "NAVI",
                "strategy": "Liquid Staking",
                "apr": 7.2,
                "risk": "Low",
                "token": "SUI"
            }
        )

        opportunities.append(
            {
                "protocol": "Haedal",
                "strategy": "haSUI Staking",
                "apr": 8.1,
                "risk": "Low",
                "token": "SUI"
            }
        )

    # Stablecoins
    stablecoins = [
        "USDC",
        "USDT",
        "AUSD",
        "BUCK"
    ]

    if any(
            coin["symbol"] in stablecoins
            for coin in balances
    ):

        opportunities.append(
            {
                "protocol": "Bucket",
                "strategy": "Stable Lending",
                "apr": 11.4,
                "risk": "Moderate",
                "token": "Stablecoins"
            }
        )

        opportunities.append(
            {
                "protocol": "Cetus",
                "strategy": "USDC Lending",
                "apr": 9.5,
                "risk": "Moderate",
                "token": "Stablecoins"
            }
        )

    # WAL holders
    if "WAL" in symbols:

        opportunities.append(
            {
                "protocol": "NAVI",
                "strategy": "Supply WAL",
                "apr": 6.5,
                "risk": "Moderate",
                "token": "WAL"
            }
        )

    return opportunities