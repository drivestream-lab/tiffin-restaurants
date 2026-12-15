from .store import tablets


def on_order_event(event: dict) -> None:
    waiting = tablets.setdefault(event["restaurant_id"], [])
    if event["type"] == "order.placed":
        waiting.append(event["order_id"])
    elif event["order_id"] in waiting:
        waiting.remove(event["order_id"])
