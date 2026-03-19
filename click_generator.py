import json
import random
import time

products = ["apple", "banana", "milk", "bread", "tea"]

for i in range(1, 6):
    event = {
        "user_id": random.randint(1000, 9999),
        "product_id": random.choice(products),
        "event_type": "click",
        "ts": int(time.time())
    }
    print(f"Published event {i}: {json.dumps(event, ensure_ascii=False)}")
    time.sleep(0.3)
