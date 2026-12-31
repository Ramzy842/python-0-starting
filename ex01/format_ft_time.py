import time
from datetime import datetime

timestamp = time.time()

print(f"Seconds since January 1, 1970: "
      f"{timestamp:,.4f} or {timestamp:.2e} "
      f"in scientific notation")
print(datetime.now().strftime("%b %d %Y"))
