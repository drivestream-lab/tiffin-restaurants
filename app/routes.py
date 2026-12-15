import httpx
from fastapi import APIRouter, HTTPException

from .store import restaurants, tablets

router = APIRouter(prefix="/restaurants")
ORDERS_URL = "http://tiffin-orders"


@router.get("/{restaurant_id}")
def get_restaurant(restaurant_id: str):
    if restaurant_id not in restaurants:
        raise HTTPException(404)
    return restaurants[restaurant_id]


@router.get("/{restaurant_id}/tablet")
def tablet(restaurant_id: str):
    return tablets.get(restaurant_id, [])


@router.post("/{restaurant_id}/orders/{order_id}/accept")
def accept(restaurant_id: str, order_id: str):
    httpx.post(f"{ORDERS_URL}/orders/{order_id}/accept").raise_for_status()
    return {"order_id": order_id, "answer": "accepted"}


@router.post("/{restaurant_id}/orders/{order_id}/reject")
def reject(restaurant_id: str, order_id: str):
    httpx.post(f"{ORDERS_URL}/orders/{order_id}/cancel").raise_for_status()
    return {"order_id": order_id, "answer": "rejected"}
