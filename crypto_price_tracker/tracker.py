
import sys, requests

API = "https://api.coingecko.com/api/v3/simple/price"

def fetch_prices(ids):
    params = {"ids": ",".join(ids), "vs_currencies":"usd"}
    r = requests.get(API, params=params, timeout=10)
    r.raise_for_status()
    return r.json()

if __name__ == "__main__":
    ids = sys.argv[1].split(",") if len(sys.argv) > 1 else ["bitcoin","ethereum"]
    data = fetch_prices(ids)
    for k,v in data.items():
        print(f"{k}: ${v.get('usd')}")
