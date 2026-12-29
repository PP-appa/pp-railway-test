import time
import urllib.request
from datetime import datetime, timezone
print('heartbeat starting', flush=True)

while True:
    ts = datetime.now(timezone.utc).isoformat()
    try:
        with urllib.request.urlopen('https://example.com', timeout=15) as resp:
            status = resp.status
    except Exception as e:
        status = f'error: {e}'
        print(f'heartbeat {ts} status={status}', flush=True)
        time.sleep(600)
