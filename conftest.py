import pytest
import random
import string

from methods.courier_methods import CourierMethods
from helper import register_new_courier_and_return_login_password


def _random_string(length: int = 10) -> str:
    
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))


@pytest.fixture
def create_and_delete_courier():
    
    credentials = register_new_courier_and_return_login_password()
    if not credentials:
        pytest.fail("Не удалось создать уникального курьера")

    login, password, _ = credentials

    yield login, password

    
    login_response = CourierMethods.login_courier(login, password)
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        if courier_id:
            CourierMethods.delete_courier(courier_id)


@pytest.fixture
def created_courier():
    
    courier_data = {
        "login": _random_string(),
        "password": _random_string(),
        "firstName": _random_string()
    }

    response = CourierMethods.create_courier(courier_data)
    assert response.status_code == 201, (
        f"Не удалось создать курьера. "
        f"Status: {response.status_code}, body: {response.text}"
    )

    yield response, courier_data

    login = courier_data["login"]
    password = courier_data["password"]

    login_response = CourierMethods.login_courier(login, password)
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
        if courier_id:
            CourierMethods.delete_courier(courier_id)

