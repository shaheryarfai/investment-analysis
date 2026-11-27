import requests
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from .dps_getReqKey import get_req_key
import numpy as np

# print(list(map(lambda x: datetime.fromtimestamp(x[0], tz=ZoneInfo("Asia/Karachi")), data["data"])))

def get_eod_quote(symbol,date=datetime.now(ZoneInfo("Asia/Karachi")).isoformat()):
    date = datetime.fromisoformat(date)
    date.replace(tzinfo=ZoneInfo("Asia/Karachi"))
    url = f"https://dps.psx.com.pk/timeseries/eod/{symbol}"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/27.2 Safari/605.1.15',
        'X-Requested-With': 'XMLHttpRequest',
        'X-Req-Id': get_req_key()
    }
    response = requests.request("GET", url, headers=headers)
    data = json.loads(response.text)
    array = np.array(list(map(lambda x: datetime.fromtimestamp(x[0], tz=ZoneInfo("Asia/Karachi")), data["data"])))
    array = np.array(array.astype('datetime64'))
    diff = array - np.datetime64(date)
    abs_diff = np.abs(diff)
    closest_index = np.argmin(abs_diff)
    closest_item = data["data"][closest_index]
    return {
              "timestamp": datetime.fromtimestamp(closest_item[0], tz=ZoneInfo("Asia/Karachi")).isoformat(),
              "close": closest_item[1]
            }