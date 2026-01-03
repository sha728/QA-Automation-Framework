from utils.api_client import post


def test_order_with_invalid_quantity_should_fail():
    payload = {
        "username": "qa_user",
        "item": "Mouse",
        "quantity": 0
    }

    response = post("/order", payload)

    # Expected: API should reject invalid quantity
    assert response.status_code == 400
