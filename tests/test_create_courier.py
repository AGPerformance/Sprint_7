import pytest
import allure

from methods.courier_methods import CourierMethods
from data import Message


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Курьера можно создать')
    def test_create_courier_success(self, created_courier):
        with allure.step('Получить результат создания курьера из фикстуры'):
            response, _ = created_courier

        with allure.step('Проверить, что статус-код 201 и возвращается {"ok": true}'):
            assert response.status_code == 201
            assert response.json() == {"ok": True}

    @allure.title('Если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_create_courier_with_existing_login_conflict(self, create_and_delete_courier):
        with allure.step('Получить логин существующего курьера'):
            login, password = create_and_delete_courier

        with allure.step('Попытаться создать курьера с тем же логином'):
            courier_data = {
                "login": login,
                "password": password,
                "firstName": "duplicate"
            }

            response = CourierMethods.create_courier(courier_data)

        with allure.step('Проверить, что статус-код 409 и корректное сообщение об ошибке'):
            assert response.status_code == 409
            assert Message.CREATE_COURIER_ALREADY_EXISTS in response.json().get("message", "")

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title('Чтобы создать курьера, нужно передать все обязательные поля')
    def test_create_courier_without_required_field_error(self, field):
        with allure.step(f'Подготовить данные без обязательного поля {field}'):
            courier_data = {
                "login": "testlogin",
                "password": "testpass",
                "firstName": "testname"
            }

            courier_data.pop(field)

        with allure.step('Отправить POST-запрос на создание курьера'):
            response = CourierMethods.create_courier(courier_data)

        with allure.step('Проверить, что статус-код 400 и корректное сообщение об ошибке'):
            assert response.status_code == 400
            assert response.json().get('message') == Message.CREATE_COURIER_MISSING_FIELDS

    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier_error(self, created_courier):
        with allure.step('Получить уже созданного курьера из фикстуры'):
            _, courier_data = created_courier

        with allure.step('Попытаться создать курьера с теми же данными ещё раз'):
            response = CourierMethods.create_courier(courier_data)

        with allure.step('Проверить, что статус-код 409 и корректное сообщение об ошибке'):
            assert response.status_code == 409
            assert Message.CREATE_COURIER_ALREADY_EXISTS in response.json().get('message', '')


