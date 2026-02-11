import requests
import random
import string

from generators import generate_order_data
from data import URL


def modify_order_data(key, value):
    
    body = generate_order_data()
    body[key] = value
    return body


def _generate_random_string(length: int) -> str:
    
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def register_new_courier_and_return_login_password():
    
    login = _generate_random_string(10)
    password = _generate_random_string(10)
    first_name = _generate_random_string(10)

    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    response = requests.post(URL.CREATE_COURIER_URL, json=payload)

    if response.status_code == 201:
        return [login, password, first_name]

    return []
