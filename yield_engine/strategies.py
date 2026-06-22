from yield_engine.providers.navi import get_navi_yields
from yield_engine.providers.cetus import get_cetus_yields


def get_yield_opportunities(balances):

    opportunities = []

    # -------------------------
    # NAVI Lending Yields
    # -------------------------
    navi = get_navi_yields()

    for pool in navi:

        wallet_symbols = [
            b["symbol"].upper()
            for b in balances
        ]

        for pool in navi:

            asset = str(pool["asset"]).upper()

            if asset in wallet_symbols:

                opportunities.append({
                    "asset": pool["asset"],
                    "strategy": "NAVI Lending",
                    "apr": f"{round(pool['supply_apr'], 2)}%",
                    "risk": "Low-Medium",
                    "reason": "Supply assets to lending protocol"
                })

    # -------------------------
    # CETUS LP Yields
    # -------------------------
    cetus = get_cetus_yields()

    for pool in cetus[:5]:  # limit noise

        opportunities.append({
            "asset": pool["pool"],
            "strategy": "Cetus LP",
            "apr": f"{round(pool['apr'], 2)}%",
            "risk": "Medium-High",
            "reason": "Liquidity provision fees + incentives"
        })

    return opportunities