import pytest
import allure
from methods.courier_method import CourierPages
from methods.order_method import OrderPage
from data.generator import CourierGenerator, OrderGenerator

# Fixture для подготовки и очистки данных курьера.
@pytest.fixture
def courier():
    with allure.step('Генерировать данные курьера'):
        courier_data = CourierGenerator.random_courier()

    # Отправляем запрос на создание курьера с новыми данными.
    with allure.step('Создать курьера'):
        response = CourierPages.create_courier(courier_data)

    yield courier_data
    
    # Удаляем курьера после завершения теста для чистоты последующих проверок
    with allure.step('Удалить курьера после теста'):
        CourierPages.delete_courier(courier_data)

# Фикстура для получения учетных данных курьера
@pytest.fixture
def courier_creds():
    with allure.step('Сгенерировать учетные данные курьера'):
        courier_data = CourierGenerator.random_courier()
        credentials = {
            'login': courier_data['login'],
            'password': courier_data['password'],
            'firstName': courier_data.get('firstName')
        }
    return credentials

# Фикстура для создания заказа и его отмены после выполнения теста.
@pytest.fixture
def created_order():
    with allure.step('Генерация данных для заказа'):
        order_data = OrderGenerator.random_order()

    order_info = OrderPage.create_order_helper(order_data)

    yield order_info

    if order_info['track']:
        with allure.step(f'Отмена заказа (track={order_info["track"]})'):
            OrderPage.cancel_order(order_info['track'])