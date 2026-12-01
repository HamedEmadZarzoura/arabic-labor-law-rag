
import truststore

truststore.inject_into_ssl()


import requests

URL = "https://laws.boe.gov.sa/BoeLaws/Laws/LawDetails/08381293-6388-48e2-8ad2-a9a700f2aa94/1"
headers = {"User-Agent": "study-script"}

response = requests.get(URL, headers=headers, timeout=30)

if response.status_code != 200:
    print("status code:", response.status_code)
    raise SystemExit

with open("data/raw/labor.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("characters:", len(response.text))