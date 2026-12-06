import requests

client = "Client"
browser = "Browser"
server = "https://example.com"

try:
    response = requests.get(server, timeout=10)

    if response.status_code == 200:
        status = "PASS"
    else:
        status = "FAILED"

except requests.RequestException:
    status = "FAILED"
