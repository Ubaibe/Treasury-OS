def analyze_portfolio_structure(balances):

    total_value = sum(
        coin["value"]
        for coin in balances
    )

    if total_value == 0:
        return {}

    allocation = []

    for coin in balances:

        percentage = (
            coin["value"] / total_value
        ) * 100

        allocation.append(
            {
                "symbol": coin["symbol"],
                "amount": coin["amount"],
                "value": coin["value"],
                "allocation": round(
                    percentage,
                    1
                )
            }
        )

    largest = max(
        allocation,
        key=lambda x: x["allocation"]
    )

    # -------------------------
    # Diversification
    # -------------------------

    if len(allocation) >= 5:

        diversification = "Excellent"

    elif len(allocation) >= 3:

        diversification = "Good"

    else:

        diversification = "Poor"

    # -------------------------
    # Stable assets
    # -------------------------

    SAFE_ASSETS = [
        "USDC",
        "USDT",
        "AUSD",
        "BUCK"
    ]

    # -------------------------
    # Risk
    # -------------------------

    if largest["symbol"] in SAFE_ASSETS:

        risk = "Low"

    elif largest["allocation"] > 70:

        risk = "High"

    elif largest["allocation"] > 40:

        risk = "Moderate"

    else:

        risk = "Low"

    # -------------------------
    # Market Position
    # -------------------------

    if largest["symbol"] in SAFE_ASSETS:

        market_position = (
            "Holding dry powder and waiting "
            "for better entry opportunities."
        )

    else:

        market_position = (
            "Capital currently deployed."
        )

    return {

        "allocation": allocation,

        "largest_position": largest["symbol"],

        "diversification": diversification,

        "risk": risk,

        "market_position": market_position
    }