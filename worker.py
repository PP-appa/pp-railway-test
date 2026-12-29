import socket
import time
import urllib.request
from datetime import datetime, timezone
socket.setdefaulttimeout(10)
print('heartbeat starting', flush=True)
while True:
    ts = datetime.now(timezone.utc).isoformat()
    print(f'heartbeat {ts} requesting https://example.com', flush=True)
        try:
        with urllib.request.urlopen('https://example.com', timeout=10) as resp:
            status = resp.status
        except Exception as e:
            status = f'error: {type(e).__name__}: {e}'
        print(f'heartbeat {ts} status={status}', flush=True)
        time.sleep(600)
