import requests, os

url = "https://generativelanguage.googleapis.com/v1beta/models"
params = {"key": os.getenv("GOOGLE_API_KEY")}
r = requests.get(url, params=params)
print(r.status_code)
for m in r.json().get("models", []):
    print(m["name"])
