import json
import os
import urllib.request
import urllib.error

HOST = "filters.godedi.net"
KEY = "8f9e4d3c2b1a0987654321fedcba9876"
CATALOG_PATH = "web-app/src/data/catalog.json"
STATIC_ROUTES = ["/", "/how-we-verify/", "/about/", "/contact/", "/affiliate-disclosure/"]

def main():
    urls = [f"https://{HOST}{route}" for route in STATIC_ROUTES]
    if os.path.exists(CATALOG_PATH):
        with open(CATALOG_PATH, "r", encoding="utf-8") as f:
            items = json.load(f)
        for item in items:
            slug = item.get("slug")
            if slug:
                urls.append(f"https://{HOST}/{slug}/")

    # Deduplikasi urutan URL
    seen = set()
    unique_urls = []
    for u in urls:
        if u not in seen:
            seen.add(u)
            unique_urls.append(u)

    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": f"https://{HOST}/{KEY}.txt",
        "urlList": unique_urls
    }

    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"[IndexNow OK] {HOST}: HTTP {resp.status} ({len(unique_urls)} URLs submitted)")
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        print(f"[IndexNow HTTP {e.code}] {HOST}: {body}")
    except Exception as exc:
        print(f"[IndexNow Error] {HOST}: {exc}")

if __name__ == "__main__":
    main()
