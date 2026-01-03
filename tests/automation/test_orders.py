from utils.api_client import post, get


def test_place_order():
    payload = {
        "username": "qa_user",
        "item": "Laptop",
        "quantity": 1
    }

    response = post("/order", payload)

    assert response.status_code == 201
    assert response.json()["message"] == "Order placed successfully"


def test_fetch_orders():
    response = get("/orders/qa_user")

    assert response.status_code == 200
    assert len(response.json()) >= 1
