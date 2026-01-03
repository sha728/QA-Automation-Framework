from utils.api_client import post


def test_user_registration():
    payload = {
        "username": "qa_user",
        "password": "test123"
    }
    response = post("/register", payload)

    assert response.status_code in [201, 409]


def test_user_login_success():
    payload = {
        "username": "qa_user",
        "password": "test123"
    }
    response = post("/login", payload)

    assert response.status_code == 200
    assert response.json()["message"] == "Login successful"


def test_user_login_failure():
    payload = {
        "username": "qa_user",
        "password": "wrongpass"
    }
    response = post("/login", payload)

    assert response.status_code == 401
