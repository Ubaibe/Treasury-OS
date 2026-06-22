SAFE_ASSETS = [
    "USDC",
    "USDT",
    "AUSD",
    "BUCK"
]

def generate_rebalance_plan(allocation,analyst_data=None, yield_data=None):

    plan = []

    if not allocation:
        return plan

    if analyst_data is None:
        analyst_data = {}

    if yield_data is None:
        yield_data = []

    largest = max(
        allocation,
        key=lambda x: x["allocation"]
    )

    # Stablecoin-heavy portfolio
    if (
            largest["symbol"] in SAFE_ASSETS
            and largest["allocation"] > 70
    ):
        excess = round(
            largest["allocation"] - 70,
            1
        )

        plan.append(
            {
                "action": "Deploy",
                "token": largest["symbol"],
                "amount": excess,
                "reason": "Large cash position detected"
            }
        )

        for item in yield_data:

            if item["protocol"] == "Bucket":

                plan.append(
                    {
                        "action": "Deploy",
                        "token": largest["symbol"],
                        "amount": round(excess / 2, 1),
                        "reason":
                            f"{item['strategy']} ({item['apr']}% APR)"
                    }
                )

                return plan

    # too concentrated
    if largest["allocation"] > 50:

        excess = round(
            largest["allocation"] - 50,
            1
        )

        plan.append(
            {
                "action": "Reduce",
                "token": largest["symbol"],
                "amount": excess,
                "reason": "Position concentration"
            }
        )

    # -------------------------
    # SUI exposure
    # -------------------------
    symbols = [
        coin["symbol"]
        for coin in allocation
    ]

    if "SUI" not in symbols:
        plan.append(
            {
                "action": "Increase",
                "token": "SUI",
                "amount": 10,
                "reason": "Core Sui ecosystem exposure"
            }
        )

    # -------------------------
    # Yield opportunities
    # -------------------------
    for item in yield_data:

        if item["protocol"] == "NAVI":

            plan.append(
                {
                    "action": "Deploy",
                    "token": item.get("token", ""),
                    "amount": 10,
                    "reason":
                        f"{item['strategy']} ({item['apr']}% APR)"
                }
            )

        elif item["protocol"] == "Haedal":

            plan.append(
                {
                    "action": "Deploy",
                    "token": item.get("token", ""),
                    "amount": 10,
                    "reason":
                        f"{item['strategy']} ({item['apr']}% APR)"
                }
            )

        elif item["protocol"] == "Bucket":

            plan.append(
                {
                    "action": "Deploy",
                    "token": "Stablecoins",
                    "amount": 5,
                    "reason":
                        f"{item['strategy']} ({item['apr']}% APR)"
                }
            )

    return plan