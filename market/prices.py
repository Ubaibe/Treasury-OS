import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BIRDEYE_API_KEY")


def get_token_price(coin_type):

    url = "https://public-api.birdeye.so/defi/price"

    headers = {
        "X-API-KEY": API_KEY,
        "x-chain": "sui"
    }

    params = {
        "address": coin_type
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )

        data = response.json()

        if (
                "data" in data
                and data["data"]
                and "value" in data["data"]
        ):

            return float(
                data["data"]["value"]
            )

    except Exception:
        pass

    return 0