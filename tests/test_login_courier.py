import pytest
import allure
from http import HTTPStatus
from methods.courier_method import CourierPages
from data.generator import CourierGenerator
from data.data_provider import INVALID_CREDENTIALS_MESSAGE, INCORRECT_LOGIN_DETAILS_MESSAGE, WRONG_PASSWORD, WRONG_LOGIN

@allure.feature('Авторизация курьера')
class TestLoginCourier:

    @allure.title('Курьер может авторизоваться')
    @allure.description('Успешная авторизация с валидными учетными данными возвращает id')
    def test_courier_can_login(self, courier):
        with allure.step('Подготовить валидные учетные данные'):
            credentials = {
                'login': courier['login'],
                'password': courier['password']
            }

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить успешный ответ и наличие id'):
            assert response.status_code == HTTPStatus.OK
            assert 'id' in response.json()
            assert isinstance(response.json()['id'], int)

    @allure.title('Для авторизации нужны все обязательные поля')
    @allure.description('Если отсутствует login или password — статус 400 и корректное сообщение')
    @pytest.mark.parametrize('missing_field', ['login', 'password'])
    def test_login_missing_required_field(self, courier, missing_field):
        with allure.step(f'Подготовить данные без поля {missing_field}'):
            credentials = {
                'login': courier['login'],
                'password': courier['password']
            }
            credentials.pop(missing_field, None)

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить статус 400 и сообщение об ошибке'):
            assert response.status_code == HTTPStatus.BAD_REQUEST
            assert response.json().get('message') == INCORRECT_LOGIN_DETAILS_MESSAGE

    @allure.title('Ошибка при неверном логине')
    @allure.description('Неверный логин приводит к статусу 404 и сообщению о ненайденном аккаунте')
    def test_login_with_wrong_login(self, courier):
        with allure.step('Подготовить данные с неверным логином'):
            credentials = {
                'login': WRONG_LOGIN,
                'password': courier['password']
            }

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить статус 404 и текст ошибки'):
            assert response.status_code == HTTPStatus.NOT_FOUND
            assert response.json().get('message') == INVALID_CREDENTIALS_MESSAGE

    @allure.title('Ошибка при неверном пароле')
    @allure.description('Неверный пароль приводит к статусу 404 и сообщению о ненайденном аккаунте')
    def test_login_with_wrong_password(self, courier):
        with allure.step('Подготовить данные с неверным паролем'):
            credentials = {
                'login': courier['login'],
                'password': WRONG_PASSWORD
            }

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить статус 404 и текст ошибки'):
            assert response.status_code == HTTPStatus.NOT_FOUND
            assert response.json().get('message') == INVALID_CREDENTIALS_MESSAGE

    @allure.title('Ошибка для несуществующего пользователя')
    @allure.description('Авторизация несуществующего аккаунта возвращает 404 и корректное сообщение')
    def test_login_nonexistent_user(self):
        with allure.step('Сгенерировать данные несуществующего курьера'):
            fake_courier = CourierGenerator.random_courier()
            credentials = {
                'login': fake_courier['login'],
                'password': fake_courier['password']
            }

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить статус 404 и текст ошибки'):
            assert response.status_code == HTTPStatus.NOT_FOUND
            assert response.json().get('message') == INVALID_CREDENTIALS_MESSAGE

    @allure.title('Успешный запрос возвращает id')
    @allure.description('Проверка, что в теле успешного ответа присутствует поле id')
    def test_login_returns_courier_id(self, courier):
        with allure.step('Подготовить валидные учетные данные'):
            credentials = {
                'login': courier['login'],
                'password': courier['password']
            }

        with allure.step('Отправить запрос на авторизацию'):
            response = CourierPages.login_courier(credentials)

        with allure.step('Проверить наличие id в ответе'):
            assert response.status_code == HTTPStatus.OK
            response_data = response.json()
            assert 'id' in response_data
            assert response_data['id'] is not None