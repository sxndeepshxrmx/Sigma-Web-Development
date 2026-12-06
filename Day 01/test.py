import requests

# <!-------Client Browser Server------> 
  #  <!-------Skeleton Car (HTML) ---BEAUTY Car Paint (CSS) ------BRAIN Car Engine (JS)----->
    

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
