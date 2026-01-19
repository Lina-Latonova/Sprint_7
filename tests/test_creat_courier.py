import pytest
import allure
from http import HTTPStatus
from data.generator import CourierGenerator
from methods.courier_method import CourierPages
from data.data_provider import MISSING_REQUIRED_FIELDS_MESSAGE, DUPLICATE_USERNAME_MESSAGE


class TestCreatCourier:

    @allure.title('Курьера можно создать')
    @allure.description('Успешное создание курьера возвращает 201 и {"ok": true}.')
    def test_create_courier_success(self, courier_creds):
        response = CourierPages.create_courier(courier_creds)

        assert response.status_code == HTTPStatus.CREATED
        assert response.json()['ok'] is True

    @allure.title('Нельзя создать двух одинаковых курьеров')
    @allure.description('Попытка создать курьера с уже существующими данными - возвращает ошибку конфликта.')
    def test_create_duplicate_courier(self, courier):
        response = CourierPages.create_courier(courier)

        assert response.status_code == HTTPStatus.CONFLICT
        assert response.json().get('message') == DUPLICATE_USERNAME_MESSAGE

    @allure.title('Для создания нужны все обязательные поля')
    @allure.description('Если отсутствует login или password — возвращается 400 и сообщение о недостаточности данных.')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_create_courier_missing_required_field(self, courier_creds, missing_field):
        courier_data = dict(courier_creds)
        courier_data.pop(missing_field, None)
        response = CourierPages.create_courier(courier_data)

        assert response.status_code == HTTPStatus.BAD_REQUEST
        assert response.json().get('message') == MISSING_REQUIRED_FIELDS_MESSAGE

    @allure.title('Если логин уже существует — возвращается ошибка')
    @allure.description('Попытка создать курьера с логином, который уже используется, возвращает сообщение об ошибке.')
    def test_create_courier_existing_login(self, courier):
        new_courier = CourierGenerator.random_courier()
        new_courier['login'] = courier['login']

        response = CourierPages.create_courier(new_courier)
        assert response.status_code == HTTPStatus.CONFLICT
        assert response.json().get('message') == DUPLICATE_USERNAME_MESSAGE