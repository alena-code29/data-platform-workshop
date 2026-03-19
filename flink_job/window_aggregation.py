from collections import defaultdict

def window_aggregate(events):
    result = defaultdict(int)

    for event in events:
        if event["event_type"] == "click":
            result[event["product_id"]] += 1

    return dict(result)

if __name__ == "__main__":
    sample_events = [
        {"product_id": "apple", "event_type": "click"},
        {"product_id": "apple", "event_type": "click"},
        {"product_id": "banana", "event_type": "click"},
    ]

    print(window_aggregate(sample_events))

