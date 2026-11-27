import re
import requests

def get_req_key():
    response = requests.request("GET", "https://dps.psx.com.pk/")
    html = response.text
    k = re.search(r'"_k"\s*:\s*"([^"]+)"', html).group(1)
    return k