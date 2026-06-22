import requests

CETUS_POOLS = "https://api.cetus.zone/v3/sui/pools"


def get_cetus_yields():

    try:
        res = requests.get(CETUS_POOLS, timeout=10)
        print(res.status_code)
        print(res.text[:1000])
        data = res.json()

        pools = []

        for p in data.get("data", []):

            pools.append({
                "pool": p.get("poolName"),
                "apr": p.get("apr", 0),
                "tvl": p.get("tvl", 0),
                "protocol": "Cetus"
            })

        return pools


    except Exception as e:

        print("CETUS ERROR:", e)

        return []