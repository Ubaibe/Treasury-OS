def analyze_wallet(allocation):

    if not allocation:
        return {}

    total_positions = len(allocation)

    largest = max(
        allocation,
        key=lambda x: x["allocation"]
    )

    stablecoins = [
        "USDC",
        "USDT",
        "AUSD",
        "BUCK"
    ]

    stablecoin_pct = round(
        sum(
            coin["allocation"]
            for coin in allocation
            if coin["symbol"] in stablecoins
        ),
        1
    )

    # Diversification
    if total_positions >= 5:
        diversification = "Excellent"

    elif total_positions >= 3:
        diversification = "Good"

    else:
        diversification = "Poor"

    # Risk
    if largest["symbol"] in stablecoins:

        risk = "Low"

    elif largest["allocation"] > 70:

        risk = "High"

    elif largest["allocation"] > 40:

        risk = "Moderate"

    else:

        risk = "Low"

    concentration_warning = (
        largest["allocation"] > 50
    )

    dry_powder = (
        stablecoin_pct >= 20
    )

    return {
        "risk": risk,

        "largest_position":
            largest["symbol"],

        "largest_weight":
            largest["allocation"],

        "stablecoin_pct":
            stablecoin_pct,

        "diversification":
            diversification,

        "dry_powder":
            dry_powder,

        "concentration_warning":
            concentration_warning
    }