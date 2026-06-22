import requests
from market.prices import get_token_price

RPC_URL = "https://fullnode.mainnet.sui.io:443"


def get_coin_metadata(coin_type):

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "suix_getCoinMetadata",
        "params": [coin_type]
    }

    try:

        response = requests.post(
            RPC_URL,
            json=payload,
            timeout=10
        )

        result = response.json()

        if "result" not in result or result["result"] is None:

            return {
                "symbol": coin_type.split("::")[-1],
                "decimals": 9,
                "name": coin_type.split("::")[-1],
                "icon_url": ""
            }

        metadata = result["result"]

        return {
            "symbol": metadata["symbol"],
            "decimals": metadata["decimals"],
            "name": metadata["name"],
            "icon_url": metadata.get(
                "iconUrl",
                ""
            )
        }

    except Exception:

        return {
            "symbol": coin_type.split("::")[-1],
            "decimals": 9,
            "name": coin_type.split("::")[-1],
            "icon_url": ""
        }


def get_balances(address):

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "suix_getAllBalances",
        "params": [address]
    }

    response = requests.post(
        RPC_URL,
        json=payload,
        timeout=10
    )

    result = response.json()

    balances = []

    if "result" not in result:

        return balances

    for coin in result["result"]:

        try:

            coin_type = coin["coinType"]

            metadata = get_coin_metadata(
                coin_type
            )

            amount = (
                int(coin["totalBalance"])
                / (10 ** metadata["decimals"])
            )

            amount = round(amount, 4)

            # remove dust balances
            if amount <= 0:

                continue

            price = get_token_price(
                coin_type
            )

            value = round(
                amount * price,
                2
            )

            print(
                metadata["symbol"],
                amount,
                price,
                value
            )

            balances.append(
                {
                    "symbol": metadata["symbol"],
                    "name": metadata["name"],
                    "amount": amount,
                    "price": price,
                    "value": value,
                    "icon_url": metadata["icon_url"],
                    "coin_type": coin_type
                }
            )

        except Exception:

            continue

    balances = sorted(
        balances,
        key=lambda x: x["value"],
        reverse=True
    )


    return balances