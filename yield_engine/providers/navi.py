import requests

NAVI_API = "https://api.naviprotocol.io/api/v1/pools"


def get_navi_yields():

    try:
        res = requests.get(NAVI_API, timeout=10)
        print(res.status_code)
        print(res.text[:1000])
        data = res.json()

        pools = []

        for item in data.get("data", []):

            pools.append({
                "asset": item.get("asset"),
                "supply_apr": item.get("supplyApy", 0),
                "borrow_apr": item.get("borrowApy", 0),
                "protocol": "NAVI"
            })

        return pools


    except Exception as e:

        print("NAVI ERROR:", e)

        return []